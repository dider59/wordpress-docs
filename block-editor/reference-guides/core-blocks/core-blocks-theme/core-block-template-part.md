---
title: "Template Part"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-theme/core-block-template-part/"
order: 184
depth: 3
last_modified: "December 21, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/packages/block-library/src/template-part/README.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-theme/core-block-site-title/"
next: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-theme/core-block-term-count/"
---
# Template Part

 Edit the different global regions of your site, like the header, footer, sidebar,
or create your own.

 * **Name:** `core/template-part`
 * **Category:** [theme](index.md)
 * **API Version:** [3](../../block-api/block-api-versions/index.md)
 * **Block Type:** [Dynamic](../../../getting-started/fundamentals/static-dynamic-rendering.md)
   (server-rendered)

## Attributes
_Defined via the [`attributes`](../../block-api/block-attributes.md)
property in block.json._

| Attribute | [Type](../../block-api/block-attributes.md#type-validation) | [Default](../../block-api/block-attributes.md#default-value) | Description |
| ---       | --- | --- | --- |
| `slug`    | `string` | — | — |
| `theme`   | `string` | — | — |
| `tagName` | `string` | — | — |
| `area`    | `string` | — | — |

## Supports
_Defined via the [`supports`](../../block-api/block-supports.md)
property in block.json._

 * [`align`](../../block-api/block-supports.md#align):
   `true`
 * [`html`](../../block-api/block-supports.md#html):
   `false`
 * [`reusable`](../../block-api/block-supports.md#reusable):
   `false`
 * [`renaming`](../../block-api/block-supports.md#renaming):
   `false`
 * [`interactivity`](../../block-api/block-supports.md#interactivity):
    - `clientNavigation`: `true`

## Block Markup
This is a [**dynamic block**](../../../getting-started/fundamentals/static-dynamic-rendering.md).
It is rendered on the server and does not save HTML in post content.

In post content, it is stored as a block comment:

```html
<!-- wp:template-part {"slug":"header","theme":"twentytwenty"} /-->
```

## Source
 * [block.json](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/template-part/block.json)
   ([reference](../../block-api/block-metadata.md))
 * [Source directory](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/template-part/)
   — browse the `edit` and `save` source files, `index.php`, and more.
