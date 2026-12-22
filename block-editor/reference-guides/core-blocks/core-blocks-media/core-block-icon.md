---
title: "Icon"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-media/core-block-icon/"
order: 111
depth: 3
last_modified: "December 21, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/packages/block-library/src/icon/README.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-media/core-block-gallery/"
next: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-media/core-block-image/"
---
# Icon

 Insert an SVG icon.

 * **Name:** `core/icon`
 * **Category:** [media](index.md)
 * **API Version:** [3](../../block-api/block-api-versions/index.md)
 * **Block Type:** [Dynamic](../../../getting-started/fundamentals/static-dynamic-rendering.md)
   (server-rendered)
 * **Keywords:** `icon`, `svg`

## Attributes
_Defined via the [`attributes`](../../block-api/block-attributes.md)
property in block.json._

| Attribute        | [Type](../../block-api/block-attributes.md#type-validation) | [Default](../../block-api/block-attributes.md#default-value) | Description |
| ---              | --- | --- | --- |
| `icon`           | `string` | — | [Role](../../block-api/block-attributes.md#role): `content` |
| `flipHorizontal` | `boolean` | `false` | — |
| `flipVertical`   | `boolean` | `false` | — |
| `rotation`       | `number` | `0` | — |

## Supports
_Defined via the [`supports`](../../block-api/block-supports.md)
property in block.json._

 * [`anchor`](../../block-api/block-supports.md#anchor):
   `true`
 * [`ariaLabel`](../../block-api/block-supports.md#arialabel):
   `true`
 * [`align`](../../block-api/block-supports.md#align):
   `"left"`, `"center"`, `"right"`
 * [`background`](../../block-api/block-supports.md#background):
    - `backgroundImage`: `true`
    - `backgroundSize`: `true`
    - `gradient`: `true`
 * [`html`](../../block-api/block-supports.md#html):
   `false`
 * [`color`](../../block-api/block-supports.md#color):
   `true`
 * [`interactivity`](../../block-api/block-supports.md#interactivity):
    - `clientNavigation`: `true`
 * [`shadow`](../../block-api/block-supports.md#shadow):
   `true`
 * [`spacing`](../../block-api/block-supports.md#spacing):
    - `padding`: `true`
    - `margin`: `true`
 * [`dimensions`](../../block-api/block-supports.md#dimensions):
    - `width`: `true`
    - `minWidth`: `true`
    - `minHeight`: `true`

## CSS Selectors
_Defined via the [`selectors`](../../block-api/block-selectors.md)
property in block.json._

 * **root**: `.wp-block-icon svg`
 * **css**: `.wp-block-icon`
 * **shadow**: `.wp-block-icon svg`
 * **spacing**:
    - margin: `.wp-block-icon`

## Block Markup
This is a [**dynamic block**](../../../getting-started/fundamentals/static-dynamic-rendering.md).
It is rendered on the server and does not save HTML in post content.

In post content, it is stored as a block comment:

```html
<!-- wp:icon /-->
```

## Source
 * [block.json](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/icon/block.json)
   ([reference](../../block-api/block-metadata.md))
 * [Source directory](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/icon/)
   — browse the `edit` and `save` source files, `index.php`, and more.
