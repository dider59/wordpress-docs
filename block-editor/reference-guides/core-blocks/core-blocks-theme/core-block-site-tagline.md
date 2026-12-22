---
title: "Site Tagline"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-theme/core-block-site-tagline/"
order: 182
depth: 3
last_modified: "December 21, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/packages/block-library/src/site-tagline/README.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-theme/core-block-site-logo/"
next: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-theme/core-block-site-title/"
---
# Site Tagline

 Describe in a few words what this site is about. This is important for search results,
sharing on social media, and gives overall clarity to visitors.

 * **Name:** `core/site-tagline`
 * **Category:** [theme](index.md)
 * **API Version:** [3](../../block-api/block-api-versions/index.md)
 * **Block Type:** [Dynamic](../../../getting-started/fundamentals/static-dynamic-rendering.md)
   (server-rendered)
 * **Keywords:** `description`

## Attributes
_Defined via the [`attributes`](../../block-api/block-attributes.md)
property in block.json._

| Attribute      | [Type](../../block-api/block-attributes.md#type-validation) | [Default](../../block-api/block-attributes.md#default-value) | Description |
| ---            | --- | --- | --- |
| `level`        | `number` | `0` | — |
| `levelOptions` | `array` | `[0,1,2,3,4,5,6]` | — |

## Supports
_Defined via the [`supports`](../../block-api/block-supports.md)
property in block.json._

 * [`anchor`](../../block-api/block-supports.md#anchor):
   `true`
 * [`align`](../../block-api/block-supports.md#align):
   `"wide"`, `"full"`
 * [`html`](../../block-api/block-supports.md#html):
   `false`
 * [`background`](../../block-api/block-supports.md#background):
    - `backgroundImage`: `true`
    - `backgroundSize`: `true`
    - `gradient`: `true`
 * [`color`](../../block-api/block-supports.md#color):
    - [`gradients`](../../block-api/block-supports.md#color-gradients):
      `true`
 * [`contentRole`](../../block-api/block-supports.md#contentrole):
   `true`
 * [`dimensions`](../../block-api/block-supports.md#dimensions):
    - `minHeight`: `true`
    - `minWidth`: `true`
 * [`spacing`](../../block-api/block-supports.md#spacing):
    - `margin`: `true`
    - `padding`: `true`
 * [`typography`](../../block-api/block-supports.md#typography):
    - [`fontSize`](../../block-api/block-supports.md#typography-fontsize):
      `true`
    - [`lineHeight`](../../block-api/block-supports.md#typography-lineheight):
      `true`
    - [`textAlign`](../../block-api/block-supports.md#typography-textalign):
      `true`
    - `fitText`: `true`
 * [`interactivity`](../../block-api/block-supports.md#interactivity):
    - `clientNavigation`: `true`
 * [`shadow`](../../block-api/block-supports.md#shadow):
   `true`

## Block Markup
This is a [**dynamic block**](../../../getting-started/fundamentals/static-dynamic-rendering.md).
It is rendered on the server and does not save HTML in post content.

In post content, it is stored as a block comment:

```html
<!-- wp:site-tagline /-->
```

## Source
 * [block.json](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/site-tagline/block.json)
   ([reference](../../block-api/block-metadata.md))
 * [Source directory](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/site-tagline/)
   — browse the `edit` and `save` source files, `index.php`, and more.
