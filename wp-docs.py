#!/usr/bin/env python3
"""
wpdev_docs.py - Build a local, LLM-friendly mirror of the 5 fixed
WordPress Developer handbooks:

    block-editor, themes, plugins, apis, advanced-administration

Pipeline:
    discover  chapter list (wp-block-wporg-chapter-list) = canonical manifest
              sitemap = completeness audit only
    fetch     ?output_format=md per page, cached, conditional, resumable
    clean     frontmatter, strip TOC/footer, rewrite internal links local
    build     docs/ tree + llms.txt + CONTENTS.md + manifest.json + report.md

Usage:
    python3 wpdev_docs.py                 # full build into ./docs
    python3 wpdev_docs.py discover        # discovery counts only, no build
    python3 wpdev_docs.py --handbook themes --handbook plugins
    python3 wpdev_docs.py --force         # ignore cache, refetch everything
    python3 wpdev_docs.py --offline       # rebuild from cache only
    python3 wpdev_docs.py --self-test     # parser/cleaner tests, no network

Standard library only. Python 3.10+.
"""

from __future__ import annotations

import argparse
import hashlib
import html
import json
import posixpath
import re
import sys
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass, field
from datetime import date
from html.parser import HTMLParser
from pathlib import Path

BASE = "https://developer.wordpress.org"
HOST = "developer.wordpress.org"

HANDBOOKS: dict[str, str] = {
    "block-editor": "Block Editor Handbook",
    "themes": "Theme Handbook",
    "plugins": "Plugin Handbook",
    "apis": "Common APIs Handbook",
    "advanced-administration": "Advanced Administration Handbook",
}

# Legacy singular prefixes that redirect to the canonical plural handbook.
ALIASES = {"/plugin/": "/plugins/", "/theme/": "/themes/"}

USER_AGENT = "wpdev-docs/1.0 (local LLM documentation mirror)"
VOID_TAGS = {"area", "base", "br", "col", "embed", "hr", "img", "input",
             "link", "meta", "param", "source", "track", "wbr"}


# --------------------------------------------------------------------------
# URL helpers
# --------------------------------------------------------------------------

def normalize_url(url: str, base: str = BASE + "/") -> str:
    """Absolute, alias-canonical, fragment/query-free page identity URL."""
    absolute = urllib.parse.urljoin(base, url.strip())
    parts = urllib.parse.urlsplit(absolute)
    path = urllib.parse.unquote(parts.path or "/")
    for alias, canonical in ALIASES.items():
        if path.startswith(alias):
            path = canonical + path[len(alias):]
            break
    path = posixpath.normpath(path)
    if not path.startswith("/"):
        path = "/" + path
    # Handbook pages are directory-style; keep a trailing slash unless the
    # last segment looks like a file (has an extension).
    if not path.endswith("/") and "." not in path.rsplit("/", 1)[-1]:
        path += "/"
    return urllib.parse.urlunsplit(("https", HOST, path, "", ""))


def url_path(url: str) -> str:
    return urllib.parse.urlsplit(url).path


def handbook_of(url: str) -> str | None:
    path = url_path(normalize_url(url))
    for slug in HANDBOOKS:
        if path == f"/{slug}/" or path.startswith(f"/{slug}/"):
            return slug
    return None


def page_segments(url: str, handbook: str) -> tuple[str, ...]:
    path = url_path(normalize_url(url))
    rest = path[len(handbook) + 2:].strip("/")
    return tuple(s for s in rest.split("/") if s) if rest else ()


def slugify_segment(segment: str) -> str:
    segment = re.sub(r"[^A-Za-z0-9._-]+", "-", segment).strip("-.")
    return segment or "page"


# --------------------------------------------------------------------------
# HTTP with cache, conditional requests, retry
# --------------------------------------------------------------------------

class FetchError(Exception):
    pass


@dataclass
class FetchResult:
    text: str
    final_url: str
    from_cache: bool


def atomic_write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(text, encoding="utf-8")
    tmp.replace(path)


class HttpClient:
    def __init__(self, cache_dir: Path, delay: float, force: bool,
                 offline: bool, verbose: bool = False):
        self.cache_dir = cache_dir
        self.delay = delay
        self.force = force
        self.offline = offline
        self.verbose = verbose
        self._lock = threading.Lock()

    def fetch(self, url: str, cache_file: Path, accept: str) -> FetchResult:
        meta_file = cache_file.with_name(cache_file.name + ".meta.json")
        meta = {}
        if meta_file.exists():
            try:
                meta = json.loads(meta_file.read_text(encoding="utf-8"))
            except (ValueError, OSError):
                meta = {}

        if self.offline:
            if cache_file.exists():
                return FetchResult(cache_file.read_text(encoding="utf-8"),
                                   meta.get("final_url", url), True)
            raise FetchError(f"offline and not cached: {url}")

        headers = {"User-Agent": USER_AGENT, "Accept": accept}
        if cache_file.exists() and not self.force:
            if meta.get("etag"):
                headers["If-None-Match"] = meta["etag"]
            if meta.get("last_modified_http"):
                headers["If-Modified-Since"] = meta["last_modified_http"]

        last_error: Exception | None = None
        for attempt in range(4):
            if self.delay:
                time.sleep(self.delay)
            request = urllib.request.Request(url, headers=headers)
            try:
                with urllib.request.urlopen(request, timeout=30) as response:
                    raw = response.read()
                    charset = response.headers.get_content_charset() or "utf-8"
                    text = raw.decode(charset, errors="replace")
                    final_url = response.geturl()
                    new_meta = {
                        "url": url,
                        "final_url": final_url,
                        "etag": response.headers.get("ETag"),
                        "last_modified_http": response.headers.get("Last-Modified"),
                        "sha256": hashlib.sha256(raw).hexdigest(),
                    }
                atomic_write(cache_file, text)
                atomic_write(meta_file, json.dumps(new_meta, indent=2))
                return FetchResult(text, final_url, False)
            except urllib.error.HTTPError as exc:
                if exc.code == 304 and cache_file.exists():
                    return FetchResult(cache_file.read_text(encoding="utf-8"),
                                       meta.get("final_url", url), True)
                last_error = FetchError(f"HTTP {exc.code} for {url}")
                if exc.code not in (429, 500, 502, 503, 504):
                    raise last_error from exc
                retry_after = exc.headers.get("Retry-After") if exc.headers else None
                wait = min(float(retry_after), 30) if retry_after and retry_after.isdigit() else 2 ** attempt
                time.sleep(wait)
            except (urllib.error.URLError, TimeoutError, OSError) as exc:
                last_error = FetchError(f"{exc} for {url}")
                time.sleep(2 ** attempt)
        raise last_error or FetchError(f"failed: {url}")


# --------------------------------------------------------------------------
# Discovery: chapter list parser
# --------------------------------------------------------------------------

@dataclass
class Page:
    handbook: str
    url: str                      # normalized identity URL
    title: str
    depth: int
    order: int
    final_url: str = ""
    raw: str = ""
    body: str = ""
    description: str = ""
    local_path: str = ""          # posix path relative to docs/
    author: str = ""
    published: str = ""
    last_modified: str = ""
    source_github: str = ""
    prev_url: str = ""
    next_url: str = ""
    tokens: int = 0
    warnings: list[str] = field(default_factory=list)


class ChapterListParser(HTMLParser):
    """Collect (href, title, depth) from .wp-block-wporg-chapter-list."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.links: list[tuple[str, str, int]] = []
        self._stack: list[str] = []
        self._chapter_root_len: int | None = None
        self._ul_depth = 0
        self._link: dict | None = None

    @property
    def _inside(self) -> bool:
        return self._chapter_root_len is not None

    def handle_starttag(self, tag, attrs):
        attr = dict(attrs)
        classes = (attr.get("class") or "").split()
        if not self._inside and "wp-block-wporg-chapter-list" in classes:
            self._chapter_root_len = len(self._stack)
            self._ul_depth = 0
        if tag not in VOID_TAGS:
            self._stack.append(tag)
        if not self._inside:
            return
        if tag == "ul":
            self._ul_depth += 1
        elif tag == "a" and attr.get("href"):
            self._link = {"href": attr["href"], "text": [],
                          "depth": max(0, self._ul_depth - 1)}

    def handle_data(self, data):
        if self._link is not None:
            self._link["text"].append(data)

    def handle_endtag(self, tag):
        if tag == "a" and self._link is not None:
            title = re.sub(r"\s+", " ", "".join(self._link["text"])).strip()
            self.links.append((self._link["href"], title, self._link["depth"]))
            self._link = None
        if self._inside and tag == "ul":
            self._ul_depth = max(0, self._ul_depth - 1)
        # Pop up to and including the matching open tag (tolerant parsing).
        if tag in self._stack:
            while self._stack:
                if self._stack.pop() == tag:
                    break
        if self._inside and len(self._stack) <= (self._chapter_root_len or 0):
            self._chapter_root_len = None
            self._ul_depth = 0
            self._link = None


def discover_handbook(client: HttpClient, handbook: str) -> list[Page]:
    root_url = f"{BASE}/{handbook}/"
    cache_file = client.cache_dir / "html" / f"{handbook}-root.html"
    result = client.fetch(root_url, cache_file, "text/html")
    parser = ChapterListParser()
    parser.feed(result.text)

    pages: list[Page] = [Page(handbook, root_url, HANDBOOKS[handbook], 0, 0)]
    seen = {root_url}
    for href, title, depth in parser.links:
        if href.startswith(("#", "javascript:", "mailto:")):
            continue
        absolute = urllib.parse.urljoin(root_url, href)
        if urllib.parse.urlsplit(absolute).netloc != HOST:
            continue
        url = normalize_url(absolute, root_url)
        if handbook_of(url) != handbook or url in seen:
            continue
        seen.add(url)
        pages.append(Page(handbook, url, title or url_path(url), depth, len(pages)))
    return pages


# --------------------------------------------------------------------------
# Sitemap audit
# --------------------------------------------------------------------------

def fetch_sitemap_urls(client: HttpClient) -> dict[str, str]:
    """Return {normalized_url: lastmod} for the whole developer site."""
    urls: dict[str, str] = {}
    queue = [f"{BASE}/sitemap.xml"]
    visited: set[str] = set()
    while queue and len(visited) < 60:
        sitemap_url = queue.pop(0)
        if sitemap_url in visited:
            continue
        visited.add(sitemap_url)
        name = hashlib.sha256(sitemap_url.encode()).hexdigest()[:16] + ".xml"
        try:
            result = client.fetch(sitemap_url, client.cache_dir / "sitemap" / name,
                                  "application/xml,text/xml")
            root = ET.fromstring(result.text.encode("utf-8"))
        except Exception as exc:  # audit must never kill the build
            print(f"  warning: sitemap skipped ({sitemap_url}): {exc}")
            continue
        is_index = root.tag.rsplit("}", 1)[-1] == "sitemapindex"
        for entry in root:
            loc = lastmod = ""
            for child in entry:
                tag = child.tag.rsplit("}", 1)[-1]
                if tag == "loc":
                    loc = (child.text or "").strip()
                elif tag == "lastmod":
                    lastmod = (child.text or "").strip()
            if not loc:
                continue
            if is_index:
                queue.append(loc)
            elif urllib.parse.urlsplit(loc).netloc == HOST:
                urls[normalize_url(loc)] = lastmod
    return urls


# --------------------------------------------------------------------------
# Markdown cleaning
# --------------------------------------------------------------------------

HEADER_RE = re.compile(r"^(Title|Author|Published|Last modified):\s*(.+?)\s*$", re.M)
GITHUB_RE = re.compile(r"\[Improve it on GitHub:[^\]]*\]\(([^)]+)\)")
PREV_RE = re.compile(r"\[\s*Previous:\s*[^\]]*\]\(([^)]+)\)")
NEXT_RE = re.compile(r"\[\s*Next:\s*[^\]]*\]\(([^)]+)\)")
LINK_RE = re.compile(r"(!?\[[^\]]*\])\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")


def split_header(raw: str) -> tuple[dict[str, str], str]:
    match = re.search(r"\n---\s*\n", raw[:3000])
    if not match:
        return {}, raw
    header = {m.group(1): m.group(2).strip()
              for m in HEADER_RE.finditer(raw[:match.start()])}
    return header, raw[match.end():]


def strip_toc_and_footer(body: str) -> str:
    # Remove the "In this article" heading and its list only. The intro
    # paragraph follows the list, before the next heading, so a naive
    # "until next heading" cut would delete real content.
    lines = body.splitlines()
    kept: list[str] = []
    in_toc = False
    for line in lines:
        if line.strip() == "## In this article":
            in_toc = True
            continue
        if in_toc:
            stripped = line.strip()
            if not stripped:
                continue
            if re.match(r"^[*\-]\s+\[", stripped):
                continue
            if "](" in stripped and "[" not in stripped.split("](", 1)[0]:
                continue  # wrapped continuation of a TOC link
            in_toc = False
        kept.append(line)
    body = "\n".join(kept)
    # Footer starts at a lone "First published" line whose tail contains
    # the last-updated / prev / next block. Only then truncate.
    for match in re.finditer(r"(?m)^First published\s*$", body):
        tail = body[match.start():]
        if "Last updated" in tail and ("Next:" in tail or "Previous:" in tail
                                       or "Edit article" in tail):
            return body[:match.start()]
    return body


def unwrap_heading_links(body: str) -> str:
    def repl(match: re.Match) -> str:
        title = re.sub(r"\s+", " ", match.group(2)).strip()
        return f"{match.group(1)} {title}"
    return re.sub(r"(?m)^(#{1,6})\s+\[([^\]]+)\]\([^)]+\)\s*$", repl, body)


def rewrite_links(body: str, page: Page, url_map: dict[str, str],
                  broken: list[str]) -> str:
    current_dir = posixpath.dirname(page.local_path) or "."

    def repl(match: re.Match) -> str:
        label, target = match.group(1), match.group(2)
        if target.startswith(("#", "mailto:", "tel:")):
            return match.group(0)
        absolute = urllib.parse.urljoin(page.final_url or page.url, target)
        parts = urllib.parse.urlsplit(absolute)
        if parts.netloc != HOST:
            return match.group(0)
        identity = normalize_url(absolute)
        anchor = f"#{parts.fragment}" if parts.fragment else ""
        if identity in url_map:
            relative = posixpath.relpath(url_map[identity], current_dir)
            return f"{label}({relative}{anchor})"
        # Internal but not in the corpus: keep absolute, drop md format flag.
        query = urllib.parse.parse_qsl(parts.query)
        query = [(k, v) for k, v in query if k != "output_format"]
        clean = urllib.parse.urlunsplit(
            ("https", HOST, parts.path, urllib.parse.urlencode(query), parts.fragment))
        if handbook_of(identity) in HANDBOOKS and "/files/" not in parts.path:
            broken.append(identity)
        return f"{label}({clean})"

    return LINK_RE.sub(repl, body)


def extract_description(body: str) -> str:
    text = re.sub(r"(?m)^# .*$", "", body, count=1)
    for block in re.split(r"\n\s*\n", text):
        block = block.strip()
        if not block or block.startswith(("#", "!", "|", "-", "*", ">", "```")):
            continue
        block = re.sub(r"!\[([^\]]*)\]\([^)]+\)", r"\1", block)
        block = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", block)
        block = re.sub(r"[*_`]+", "", block)
        block = re.sub(r"\s+", " ", block).strip()
        if len(block) > 30:
            return block[:197].rstrip() + ("..." if len(block) > 200 else "")
    return ""


def clean_page(page: Page, url_map: dict[str, str], broken: list[str]) -> None:
    header, body = split_header(page.raw)
    page.title = header.get("Title") or page.title
    page.author = header.get("Author", "")
    page.published = header.get("Published", "")
    page.last_modified = header.get("Last modified", "")

    github = GITHUB_RE.search(page.raw)
    page.source_github = github.group(1) if github else ""
    prev = PREV_RE.search(page.raw)
    nxt = NEXT_RE.search(page.raw)
    page.prev_url = normalize_url(prev.group(1)) if prev else ""
    page.next_url = normalize_url(nxt.group(1)) if nxt else ""

    body = strip_toc_and_footer(body)
    body = unwrap_heading_links(body)
    body = html.unescape(body).replace("\xa0", " ")
    body = re.sub(r"(?m)^(\s*)```(?:language|lang)-([A-Za-z0-9_+-]+)\s*$",
                  r"\1```\2", body)
    body = rewrite_links(body, page, url_map, broken)
    body = re.sub(r"\n{3,}", "\n\n", body).strip() + "\n"
    if not body.startswith("# "):
        body = f"# {page.title}\n\n" + body
    page.body = body
    page.description = extract_description(body)
    page.tokens = max(1, round(len(body) / 4))

    if len(body) < 200:
        page.warnings.append("suspiciously short body")
    if len(re.findall(r"(?m)^\s*```", body)) % 2:
        page.warnings.append("unbalanced code fences")
    if "output_format=md" in body:
        page.warnings.append("leftover output_format=md link")
    if re.search(r"&(nbsp|lt|gt|amp|quot);", body):
        page.warnings.append("leftover HTML entity")


def frontmatter(page: Page) -> str:
    fields = [
        ("title", page.title),
        ("handbook", page.handbook),
        ("url", page.final_url or page.url),
        ("order", page.order),
        ("depth", page.depth),
        ("last_modified", page.last_modified),
        ("source_github", page.source_github),
        ("prev", page.prev_url),
        ("next", page.next_url),
    ]
    lines = ["---"]
    for key, value in fields:
        if value in ("", None):
            continue
        lines.append(f"{key}: {json.dumps(value, ensure_ascii=False)}"
                     if isinstance(value, str) else f"{key}: {value}")
    lines.append("---\n")
    return "\n".join(lines)


# --------------------------------------------------------------------------
# Local paths
# --------------------------------------------------------------------------

def assign_local_paths(pages: list[Page]) -> list[str]:
    """Section pages (with children) become dir/index.md, leaves name.md."""
    collisions: list[str] = []
    by_handbook: dict[str, list[Page]] = {}
    for page in pages:
        by_handbook.setdefault(page.handbook, []).append(page)
    used: dict[str, Page] = {}
    for handbook, group in by_handbook.items():
        segment_sets = [page_segments(p.url, handbook) for p in group]
        for page, segments in zip(group, segment_sets):
            safe = [slugify_segment(s) for s in segments]
            if not safe:
                relative = f"{handbook}/index.md"
            elif any(len(other) > len(segments) and other[:len(segments)] == segments
                     for other in segment_sets):
                relative = f"{handbook}/{'/'.join(safe)}/index.md"
            else:
                relative = f"{handbook}/{'/'.join(safe)}.md"
            if relative in used:
                collisions.append(f"{relative}: {used[relative].url} vs {page.url}")
                relative = relative[:-3] + f"-{page.order}.md"
            used[relative] = page
            page.local_path = relative
    return collisions


# --------------------------------------------------------------------------
# Fetch stage
# --------------------------------------------------------------------------

def cache_path_for(client: HttpClient, page: Page) -> Path:
    segments = page_segments(page.url, page.handbook)
    name = "/".join(slugify_segment(s) for s in segments) or "_root"
    return client.cache_dir / "raw" / page.handbook / f"{name}.md"


def fetch_page(client: HttpClient, page: Page) -> str | None:
    """Return error string or None. Fills page.raw / page.final_url."""
    md_url = page.url + "?output_format=md"
    try:
        result = client.fetch(md_url, cache_path_for(client, page), "text/markdown")
    except FetchError as exc:
        return str(exc)
    text = result.text.lstrip()
    if text.lower().startswith(("<!doctype html", "<html")):
        return f"expected Markdown, got HTML: {md_url}"
    page.raw = result.text
    page.final_url = normalize_url(result.final_url)
    return None


# --------------------------------------------------------------------------
# Build outputs
# --------------------------------------------------------------------------

def write_contents(output: Path, handbook: str, pages: list[Page]) -> None:
    lines = [f"# {HANDBOOKS[handbook]} - Contents", "",
             f"Source: {BASE}/{handbook}/", ""]
    for page in pages:
        relative = posixpath.relpath(page.local_path, handbook)
        indent = "  " * page.depth
        lines.append(f"{indent}- [{page.title}]({relative})")
    atomic_write(output / handbook / "CONTENTS.md", "\n".join(lines) + "\n")


def write_llms_txt(output: Path, grouped: dict[str, list[Page]]) -> None:
    lines = ["# WordPress Developer Documentation (local mirror)", "",
             "> Local Markdown mirror of 5 developer.wordpress.org handbooks, "
             "for LLM context. Start here, open the handbook CONTENTS.md for "
             "the full chapter list, then load only the pages you need. "
             "Every page carries its source URL in frontmatter.", ""]
    for handbook, pages in grouped.items():
        lines += [f"## {HANDBOOKS[handbook]}", "",
                  f"- [Full contents]({handbook}/CONTENTS.md): "
                  f"{len(pages)} pages in chapter order"]
        sections = [p for p in pages[1:]
                    if p.local_path.endswith("/index.md") and p.depth <= 1][:25]
        for page in sections:
            desc = f": {page.description}" if page.description else ""
            lines.append(f"- [{page.title}]({page.local_path}){desc}")
        lines.append("")
    atomic_write(output / "llms.txt", "\n".join(lines))


def write_agents_md(output: Path) -> None:
    handbooks = "\n".join(f"- `{slug}/` - {title} (`{slug}/CONTENTS.md`)"
                          for slug, title in HANDBOOKS.items())
    text = f"""# Using this documentation

Local Markdown mirror of developer.wordpress.org handbooks.

{handbooks}

Rules for agents:
- Read `llms.txt` first, then the relevant `CONTENTS.md`.
- Search before loading: `rg -i "term" .` inside this folder.
- Load the smallest relevant page or chapter, never a whole handbook.
- Cite the `url` from the page frontmatter as the source.
- `manifest.json` has page order, token estimates, and last-modified dates.
"""
    atomic_write(output / "AGENTS.md", text)


def write_manifest(output: Path, grouped: dict[str, list[Page]]) -> None:
    manifest = {
        "source": BASE,
        "handbooks": {slug: {"title": HANDBOOKS[slug], "pages": len(pages),
                             "tokens_approx": sum(p.tokens for p in pages)}
                      for slug, pages in grouped.items()},
        "pages": [
            {"handbook": p.handbook, "order": p.order, "depth": p.depth,
             "title": p.title, "url": p.final_url or p.url,
             "path": p.local_path, "last_modified": p.last_modified,
             "source_github": p.source_github, "tokens_approx": p.tokens}
            for pages in grouped.values() for p in pages
        ],
    }
    atomic_write(output / "manifest.json",
                 json.dumps(manifest, indent=2, ensure_ascii=False) + "\n")


def capped(items: list[str], limit: int = 50) -> list[str]:
    shown = [f"- {item}" for item in items[:limit]]
    if len(items) > limit:
        shown.append(f"- ... and {len(items) - limit} more")
    return shown or ["- none"]


def write_report(output: Path, stats: dict[str, dict]) -> None:
    lines = ["# Build report", "", f"Snapshot date: {date.today().isoformat()}",
             f"Source: {BASE}", "",
             "| Handbook | Pages | Tokens approx | Failed | Duplicates merged |",
             "| --- | ---: | ---: | ---: | ---: |"]
    for slug, s in stats.items():
        lines.append(f"| {slug} | {s['pages']} | {s['tokens']} | "
                     f"{len(s['failed'])} | {len(s['duplicates'])} |")
    for slug, s in stats.items():
        lines += ["", f"## {slug}", "",
                  f"Discovered in chapter list: {s['discovered']}. "
                  f"In sitemap under prefix: {s['sitemap_total']}. "
                  f"Next-chain mismatches: {len(s['next_mismatches'])}.", "",
                  "### Failed fetches", *capped(s["failed"]), "",
                  "### Duplicates merged (same final URL)", *capped(s["duplicates"]), "",
                  "### In sitemap, not in chapter list (review: orphan or missing)",
                  *capped(s["sitemap_only"]), "",
                  "### In chapter list, not in sitemap", *capped(s["chapter_only"]), "",
                  "### Broken internal links (handbook page not in corpus)",
                  *capped(sorted(set(s["broken_links"]))), "",
                  "### Page warnings", *capped(s["warnings"])]
    atomic_write(output / "report.md", "\n".join(lines) + "\n")


# --------------------------------------------------------------------------
# Main pipeline
# --------------------------------------------------------------------------

def run(args: argparse.Namespace) -> int:
    output = Path(args.output)
    client = HttpClient(Path(args.cache), args.delay, args.force, args.offline)
    selected = args.handbook or list(HANDBOOKS)

    sitemap_urls: dict[str, str] = {}
    if not args.no_sitemap:
        print("Fetching sitemap for audit...")
        sitemap_urls = fetch_sitemap_urls(client)
        print(f"  {len(sitemap_urls)} URLs in sitemap")

    grouped: dict[str, list[Page]] = {}
    stats: dict[str, dict] = {}
    any_failure = False

    for handbook in selected:
        print(f"\n[{handbook}] discovering...")
        try:
            pages = discover_handbook(client, handbook)
        except FetchError as exc:
            print(f"  ERROR: {exc}")
            any_failure = True
            continue

        chapter_urls = {p.url for p in pages}
        sitemap_prefix = {u for u in sitemap_urls if handbook_of(u) == handbook}
        sitemap_only = sorted(sitemap_prefix - chapter_urls)
        chapter_only = sorted(chapter_urls - sitemap_prefix) if sitemap_urls else []
        print(f"  chapter list: {len(pages)} pages, "
              f"sitemap: {len(sitemap_prefix)}, sitemap-only: {len(sitemap_only)}")

        if len(pages) <= 1 and sitemap_prefix:
            print("  WARNING: chapter list empty, falling back to sitemap order")
            pages = [Page(handbook, u, url_path(u), 0, i)
                     for i, u in enumerate(sorted(sitemap_prefix))]

        if args.command == "discover":
            grouped[handbook] = pages
            continue

        print(f"[{handbook}] fetching Markdown...")
        failed: list[str] = []
        done = 0
        with ThreadPoolExecutor(max_workers=args.concurrency) as pool:
            futures = {pool.submit(fetch_page, client, p): p for p in pages}
            for future in as_completed(futures):
                page = futures[future]
                error = future.result()
                done += 1
                if done % 50 == 0 or done == len(pages):
                    print(f"  {done}/{len(pages)}")
                if error:
                    failed.append(error)
        if failed:
            any_failure = True
        pages = [p for p in pages if p.raw]

        # Dedupe by final URL (legacy aliases, redirects), keep first in order.
        seen_final: dict[str, Page] = {}
        duplicates: list[str] = []
        unique: list[Page] = []
        for page in pages:
            if page.final_url in seen_final:
                duplicates.append(f"{page.url} -> {page.final_url} "
                                  f"(kept {seen_final[page.final_url].url})")
                continue
            seen_final[page.final_url] = page
            unique.append(page)
        pages = unique
        for index, page in enumerate(pages):
            page.order = index

        grouped[handbook] = pages
        stats[handbook] = {
            "discovered": len(chapter_urls), "pages": len(pages),
            "tokens": 0, "failed": failed, "duplicates": duplicates,
            "sitemap_total": len(sitemap_prefix), "sitemap_only": sitemap_only,
            "chapter_only": chapter_only, "broken_links": [],
            "warnings": [], "next_mismatches": [],
        }

    if args.command == "discover":
        print("\nDiscovery only. Run without 'discover' to build docs/.")
        return 1 if any_failure else 0

    all_pages = [p for pages in grouped.values() for p in pages]
    if not all_pages:
        print("No pages fetched. Nothing built.")
        return 1

    collisions = assign_local_paths(all_pages)
    url_map: dict[str, str] = {}
    for page in all_pages:
        url_map[page.url] = page.local_path
        url_map[page.final_url] = page.local_path

    for handbook, pages in grouped.items():
        broken: list[str] = []
        for page in pages:
            clean_page(page, url_map, broken)
            atomic_write(output / page.local_path, frontmatter(page) + page.body)
            stats[handbook]["warnings"] += [f"{page.local_path}: {w}"
                                            for w in page.warnings]
        stats[handbook]["broken_links"] = broken
        stats[handbook]["tokens"] = sum(p.tokens for p in pages)
        # Validate Next chain against chapter order.
        for current, following in zip(pages, pages[1:]):
            if current.next_url and current.next_url != following.final_url:
                stats[handbook]["next_mismatches"].append(
                    f"{current.url} next={current.next_url} "
                    f"expected {following.final_url}")
        write_contents(output, handbook, pages)
        print(f"[{handbook}] wrote {len(pages)} pages, "
              f"~{stats[handbook]['tokens']} tokens")

    if collisions:
        print("Path collisions renamed:", *collisions, sep="\n  ")
    write_llms_txt(output, grouped)
    write_agents_md(output)
    write_manifest(output, grouped)
    write_report(output, stats)

    total = sum(len(p) for p in grouped.values())
    tokens = sum(s["tokens"] for s in stats.values())
    print(f"\nDone: {total} pages, ~{tokens} tokens -> {output}/")
    print(f"Start with {output}/llms.txt, check {output}/report.md")
    return 1 if any_failure else 0


# --------------------------------------------------------------------------
# Self-test (no network)
# --------------------------------------------------------------------------

def self_test() -> int:
    parser = ChapterListParser()
    parser.feed("""
      <nav class="wp-block-wporg-chapter-list"><ul>
        <li><a href="/themes/getting-started/">Getting Started</a>
          <ul><li><a href="/themes/getting-started/what-is-a-theme/">What Is a Theme?</a></li></ul>
        </li>
        <li><a href="https://example.com/x">External</a></li>
      </ul></nav><p>outside</p>""")
    assert parser.links[0] == ("/themes/getting-started/", "Getting Started", 0), parser.links
    assert parser.links[1][2] == 1, parser.links

    assert normalize_url("/plugin/hooks/") == f"{BASE}/plugins/hooks/"
    assert normalize_url("/themes/core-concepts") == f"{BASE}/themes/core-concepts/"
    assert handbook_of(f"{BASE}/apis/hooks/") == "apis"

    page = Page("block-editor", f"{BASE}/block-editor/reference-guides/block-api/block-metadata/",
                "Metadata", 2, 5)
    page.final_url = page.url
    page.local_path = "block-editor/reference-guides/block-api/block-metadata.md"
    page.raw = """Title: Metadata in block.json
Last modified: October 14, 2026

---

# Metadata in block.json

## In this article

 * [Name](https://developer.wordpress.org/block-editor/reference-guides/block-api/block-metadata/?output_format=md#name)

Intro paragraph that is long enough to become the description text here.

## [Name](https://developer.wordpress.org/block-editor/reference-guides/block-api/block-metadata/?output_format=md#name)

See [registration](https://developer.wordpress.org/block-editor/getting-started/registration/)
and [a function](https://developer.wordpress.org/reference/functions/register_block_type/).
Use &lt;!-- wp:notice --&gt; markup&nbsp;here.

    ```language-json
    { "apiVersion": 3 }
    ```

First published

April 21, 2021

Last updated

October 14, 2026

 [Next: Supports](https://developer.wordpress.org/block-editor/reference-guides/block-api/block-supports/)
"""
    url_map = {f"{BASE}/block-editor/getting-started/registration/":
               "block-editor/getting-started/registration.md"}
    broken: list[str] = []
    clean_page(page, url_map, broken)
    assert "In this article" not in page.body
    assert "First published" not in page.body
    assert "## Name" in page.body
    assert "(../../getting-started/registration.md)" in page.body, page.body
    assert "reference/functions/register_block_type/" in page.body
    assert "<!-- wp:notice -->" in page.body
    assert "```json" in page.body
    assert page.next_url.endswith("/block-supports/")
    assert page.description.startswith("Intro paragraph")
    assert not broken

    pages = [Page("themes", f"{BASE}/themes/", "Themes", 0, 0),
             Page("themes", f"{BASE}/themes/getting-started/", "GS", 0, 1),
             Page("themes", f"{BASE}/themes/getting-started/what-is-a-theme/", "W", 1, 2)]
    assign_local_paths(pages)
    assert [p.local_path for p in pages] == [
        "themes/index.md", "themes/getting-started/index.md",
        "themes/getting-started/what-is-a-theme.md"]
    print("self-test: all assertions passed")
    return 0


def main(argv: list[str] | None = None) -> int:
    arg_parser = argparse.ArgumentParser(
        description="Build local LLM-friendly WordPress developer docs (5 handbooks).")
    arg_parser.add_argument("command", nargs="?", default="all",
                            choices=["all", "discover"])
    arg_parser.add_argument("--output", default="docs",
                            help="output folder (default: ./docs)")
    arg_parser.add_argument("--cache", default=".wpdev-docs-cache",
                            help="raw cache folder (default: ./.wpdev-docs-cache)")
    arg_parser.add_argument("--handbook", action="append", choices=list(HANDBOOKS),
                            help="limit to handbook(s), repeatable")
    arg_parser.add_argument("--concurrency", type=int, default=2)
    arg_parser.add_argument("--delay", type=float, default=0.5,
                            help="seconds between requests per worker")
    arg_parser.add_argument("--force", action="store_true", help="ignore cache")
    arg_parser.add_argument("--offline", action="store_true", help="cache only")
    arg_parser.add_argument("--no-sitemap", action="store_true")
    arg_parser.add_argument("--self-test", action="store_true")
    args = arg_parser.parse_args(argv)
    if args.self_test:
        return self_test()
    try:
        return run(args)
    except KeyboardInterrupt:
        print("\nInterrupted. Cache is kept, rerun to resume.")
        return 130


if __name__ == "__main__":
    sys.exit(main())
