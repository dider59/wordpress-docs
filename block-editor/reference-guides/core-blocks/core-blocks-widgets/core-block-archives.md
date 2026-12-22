---
title: "Archives"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-widgets/core-block-archives/"
order: 191
depth: 3
last_modified: "October 14, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/packages/block-library/src/archives/README.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-widgets/"
next: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-widgets/core-block-calendar/"
---
# Archives

 Display a date archive of your posts.

 * **Name:** `core/archives`
 * **Category:** [widgets](index.md)
 * **API Version:** [3](../../block-api/block-api-versions/index.md)
 * **Block Type:** [Dynamic](../../../getting-started/fundamentals/static-dynamic-rendering.md)
   (server-rendered)

## Attributes
_Defined via the [`attributes`](../../block-api/block-attributes.md)
property in block.json._

| Attribute           | [Type](../../block-api/block-attributes.md#type-validation) | [Default](../../block-api/block-attributes.md#default-value) | Description |
| ---                 | --- | --- | --- |
| `displayAsDropdown` | `boolean` | `false` | — |
| `showLabel`         | `boolean` | `true` | — |
| `showPostCounts`    | `boolean` | `false` | — |
| `type`              | `string` | `"monthly"` | — |

## Supports
_Defined via the [`supports`](../../block-api/block-supports.md)
property in block.json._

 * [`anchor`](../../block-api/block-supports.md#anchor):
   `true`
 * [`align`](../../block-api/block-supports.md#align):
   `true`
 * [`background`](../../block-api/block-supports.md#background):
    - `backgroundImage`: `true`
    - `backgroundSize`: `true`
    - `gradient`: `true`
 * [`dimensions`](../../block-api/block-supports.md#dimensions):
    - `minHeight`: `true`
 * [`html`](../../block-api/block-supports.md#html):
   `false`
 * [`spacing`](../../block-api/block-supports.md#spacing):
    - `margin`: `true`
    - `padding`: `true`
 * [`typography`](../../block-api/block-supports.md#typography):
    - [`fontSize`](../../block-api/block-supports.md#typography-fontsize):
      `true`
    - [`lineHeight`](../../block-api/block-supports.md#typography-lineheight):
      `true`
 * [`color`](../../block-api/block-supports.md#color):
    - [`gradients`](../../block-api/block-supports.md#color-gradients):
      `true`
    - [`link`](../../block-api/block-supports.md#color-link):
      `true`
 * [`interactivity`](../../block-api/block-supports.md#interactivity):
    - `clientNavigation`: `true`

## Block Markup
This is a [**dynamic block**](../../../getting-started/fundamentals/static-dynamic-rendering.md).
It is rendered on the server and does not save HTML in post content.

In post content, it is stored as a block comment:

```html
<!-- wp:archives {"displayAsDropdown":false,"showPostCounts":false} /-->
```

## Source
 * [block.json](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/archives/block.json)
   ([reference](../../block-api/block-metadata.md))
 * [Source directory](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/archives/)
   — browse the `edit` and `save` source files, `index.php`, and more.
