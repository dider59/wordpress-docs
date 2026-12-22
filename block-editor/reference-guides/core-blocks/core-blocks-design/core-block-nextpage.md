---
title: "Page Break"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-design/core-block-nextpage/"
order: 94
depth: 3
last_modified: "December 21, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/packages/block-library/src/nextpage/README.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-design/core-block-navigation-submenu/"
next: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-design/core-block-separator/"
---
# Page Break

 Separate your content into a multi-page experience.

 * **Name:** `core/nextpage`
 * **Category:** [design](index.md)
 * **API Version:** [3](../../block-api/block-api-versions/index.md)
 * **Block Type:** [Static](../../../getting-started/fundamentals/static-dynamic-rendering.md)
   (saved in post content)
 * **Keywords:** `next page`, `pagination`

## Block Relationships
**[Parent](../../block-api/block-metadata.md#parent)
blocks (direct):**
 – [`core/post-content`](../core-blocks-theme/core-block-post-content.md)

## Attributes
_Defined via the [`attributes`](../../block-api/block-attributes.md)
property in block.json._

_This block has no custom attributes._

## Supports
_Defined via the [`supports`](../../block-api/block-supports.md)
property in block.json._

 * [`customClassName`](../../block-api/block-supports.md#customclassname):
   `false`
 * [`className`](../../block-api/block-supports.md#classname):
   `false`
 * [`html`](../../block-api/block-supports.md#html):
   `false`
 * [`visibility`](../../block-api/block-supports.md#visibility):
   `false`
 * [`interactivity`](../../block-api/block-supports.md#interactivity):
    - `clientNavigation`: `true`
 * `customCSS`: `false`

## Block Markup
This is a [**static block**](../../../getting-started/fundamentals/static-dynamic-rendering.md).
The markup is saved directly in the post content.

```html
<!-- wp:core/nextpage -->
<!--nextpage-->
<!-- /wp:core/nextpage -->
```

## Source
 * [block.json](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/nextpage/block.json)
   ([reference](../../block-api/block-metadata.md))
 * [Source directory](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/nextpage/)
   — browse the `edit` and `save` source files, `index.php`, and more.
