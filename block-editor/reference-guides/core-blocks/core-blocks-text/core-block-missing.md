---
title: "Unsupported"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-text/core-block-missing/"
order: 131
depth: 3
last_modified: "December 21, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/packages/block-library/src/missing/README.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-text/core-block-math/"
next: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-text/core-block-paragraph/"
---
# Unsupported

 Your site doesn’t include support for this block.

 * **Name:** `core/missing`
 * **Category:** [text](index.md)
 * **API Version:** [3](../../block-api/block-api-versions/index.md)
 * **Block Type:** [Static](../../../getting-started/fundamentals/static-dynamic-rendering.md)
   (saved in post content)

## Attributes
_Defined via the [`attributes`](../../block-api/block-attributes.md)
property in block.json._

| Attribute                    | [Type](../../block-api/block-attributes.md#type-validation) | [Default](../../block-api/block-attributes.md#default-value) | Description |
| ---                          | --- | --- | --- |
| `originalName`               | `string` | — | — |
| `originalUndelimitedContent` | `string` | — | — |
| `originalContent`            | `string` | — | [Source](../../block-api/block-attributes.md#value-source): `raw` |

## Supports
_Defined via the [`supports`](../../block-api/block-supports.md)
property in block.json._

 * [`className`](../../block-api/block-supports.md#classname):
   `false`
 * [`customClassName`](../../block-api/block-supports.md#customclassname):
   `false`
 * [`inserter`](../../block-api/block-supports.md#inserter):
   `false`
 * [`html`](../../block-api/block-supports.md#html):
   `false`
 * [`lock`](../../block-api/block-supports.md#lock):
   `false`
 * [`reusable`](../../block-api/block-supports.md#reusable):
   `false`
 * [`renaming`](../../block-api/block-supports.md#renaming):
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
<!-- wp:unregistered/example {"attr1":"One","attr2":"Two"} -->
<p>Testing missing block with some</p>
<div class="wp-some-class">
    HTML <span style="color: red;">content</span>
</div>
<!-- /wp:unregistered/example -->
```

## Source
 * [block.json](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/missing/block.json)
   ([reference](../../block-api/block-metadata.md))
 * [Source directory](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/missing/)
   — browse the `edit` and `save` source files, `index.php`, and more.
