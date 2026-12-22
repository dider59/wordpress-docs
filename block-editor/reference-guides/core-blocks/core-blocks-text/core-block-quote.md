---
title: "Quote"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-text/core-block-quote/"
order: 135
depth: 3
last_modified: "December 21, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/packages/block-library/src/quote/README.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-text/core-block-pullquote/"
next: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-text/core-block-table/"
---
# Quote

 Give quoted text visual emphasis.

 * **Name:** `core/quote`
 * **Category:** [text](index.md)
 * **API Version:** [3](../../block-api/block-api-versions/index.md)
 * **Block Type:** [Static](../../../getting-started/fundamentals/static-dynamic-rendering.md)
   (saved in post content)
 * **Keywords:** `blockquote`, `cite`

## Attributes
_Defined via the [`attributes`](../../block-api/block-attributes.md)
property in block.json._

| Attribute   | [Type](../../block-api/block-attributes.md#type-validation) | [Default](../../block-api/block-attributes.md#default-value) | Description |
| ---         | --- | --- | --- |
| `value`     | `string` | `""` | [Source](../../block-api/block-attributes.md#value-source): `html`. [Selector](../../block-api/block-attributes.md#value-source): `blockquote`. [Role](../../block-api/block-attributes.md#role): `content` |
| `citation`  | `rich-text` | — | [Source](../../block-api/block-attributes.md#value-source): `rich-text`. [Selector](../../block-api/block-attributes.md#value-source): `cite`. [Role](../../block-api/block-attributes.md#role): `content` |
| `textAlign` | `string` | — | — |

## Supports
_Defined via the [`supports`](../../block-api/block-supports.md)
property in block.json._

 * [`anchor`](../../block-api/block-supports.md#anchor):
   `true`
 * [`align`](../../block-api/block-supports.md#align):
   `"left"`, `"right"`, `"wide"`, `"full"`
 * [`html`](../../block-api/block-supports.md#html):
   `false`
 * [`background`](../../block-api/block-supports.md#background):
    - `backgroundImage`: `true`
    - `backgroundSize`: `true`
    - `gradient`: `true`
 * [`dimensions`](../../block-api/block-supports.md#dimensions):
    - `minHeight`: `true`
    - `minWidth`: `true`
 * [`typography`](../../block-api/block-supports.md#typography):
    - [`fontSize`](../../block-api/block-supports.md#typography-fontsize):
      `true`
    - [`lineHeight`](../../block-api/block-supports.md#typography-lineheight):
      `true`
 * [`color`](../../block-api/block-supports.md#color):
    - [`gradients`](../../block-api/block-supports.md#color-gradients):
      `true`
    - [`heading`](../../block-api/block-supports.md#color-heading):
      `true`
    - [`link`](../../block-api/block-supports.md#color-link):
      `true`
    - [`button`](../../block-api/block-supports.md#color-button):
      `true`
 * [`shadow`](../../block-api/block-supports.md#shadow):
   `true`
 * [`layout`](../../block-api/block-supports.md#layout):
    - [`allowEditing`](../../block-api/block-supports.md#layout-allowediting):
      `false`
 * [`spacing`](../../block-api/block-supports.md#spacing):
    - `blockGap`: `true`
    - `padding`: `true`
    - `margin`: `true`
 * [`interactivity`](../../block-api/block-supports.md#interactivity):
    - `clientNavigation`: `true`
 * [`allowedBlocks`](../../block-api/block-supports.md#allowedblocks):
   `true`

## Block Styles
_Defined via the [`styles`](../../block-api/block-styles.md)
property in block.json._

| Style Name | Label   | Default |
| ---        | ---     | --- |
| `default`  | Default | Yes |
| `plain`    | Plain   | No |

## Block Markup
This is a [**static block**](../../../getting-started/fundamentals/static-dynamic-rendering.md).
The markup is saved directly in the post content.

```html
<!-- wp:quote {"value":""} -->
<!-- Content... -->
<!-- /wp:quote -->
```

## Source
 * [block.json](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/quote/block.json)
   ([reference](../../block-api/block-metadata.md))
 * [Source directory](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/quote/)
   — browse the `edit` and `save` source files, `index.php`, and more.
