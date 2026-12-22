---
title: "List"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-text/core-block-list/"
order: 129
depth: 3
last_modified: "December 21, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/packages/block-library/src/list/README.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-text/core-block-list-item/"
next: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-text/core-block-math/"
---
# List

 An organized collection of items displayed in a specific order.

 * **Name:** `core/list`
 * **Category:** [text](index.md)
 * **API Version:** [3](../../block-api/block-api-versions/index.md)
 * **Block Type:** [Hybrid](../../../getting-started/fundamentals/static-dynamic-rendering.md)
   (static save + server enhancements)
 * **Keywords:** `bullet list`, `ordered list`, `numbered list`

## Block Relationships
**[Allowed](../../block-api/block-metadata.md#allowed-blocks)
inner blocks:**
 – [`core/list-item`](core-block-list-item.md)

## Attributes
_Defined via the [`attributes`](../../block-api/block-attributes.md)
property in block.json._

| Attribute     | [Type](../../block-api/block-attributes.md#type-validation) | [Default](../../block-api/block-attributes.md#default-value) | Description |
| ---           | --- | --- | --- |
| `ordered`     | `boolean` | `false` | [Role](../../block-api/block-attributes.md#role): `content` |
| `values`      | `string` | `""` | [Source](../../block-api/block-attributes.md#value-source): `html`. [Selector](../../block-api/block-attributes.md#value-source): `ol,ul`. [Role](../../block-api/block-attributes.md#role): `content` |
| `type`        | `string` | — | — |
| `start`       | `number` | — | — |
| `reversed`    | `boolean` | — | — |
| `placeholder` | `string` | — | — |

## Supports
_Defined via the [`supports`](../../block-api/block-supports.md)
property in block.json._

 * [`anchor`](../../block-api/block-supports.md#anchor):
   `true`
 * [`align`](../../block-api/block-supports.md#align):
   `"wide"`, `"full"`
 * [`html`](../../block-api/block-supports.md#html):
   `false`
 * [`typography`](../../block-api/block-supports.md#typography):
    - [`fontSize`](../../block-api/block-supports.md#typography-fontsize):
      `true`
    - [`lineHeight`](../../block-api/block-supports.md#typography-lineheight):
      `true`
 * [`background`](../../block-api/block-supports.md#background):
    - `backgroundImage`: `true`
    - `backgroundSize`: `true`
    - `gradient`: `true`
 * [`color`](../../block-api/block-supports.md#color):
    - [`gradients`](../../block-api/block-supports.md#color-gradients):
      `true`
    - [`link`](../../block-api/block-supports.md#color-link):
      `true`
 * [`dimensions`](../../block-api/block-supports.md#dimensions):
    - `minHeight`: `true`
    - `minWidth`: `true`
 * [`spacing`](../../block-api/block-supports.md#spacing):
    - `margin`: `true`
    - `padding`: `true`
 * [`shadow`](../../block-api/block-supports.md#shadow):
   `true`
 * [`interactivity`](../../block-api/block-supports.md#interactivity):
    - `clientNavigation`: `true`
 * [`listView`](../../block-api/block-supports.md#listview):
   `true`

## CSS Selectors
_Defined via the [`selectors`](../../block-api/block-selectors.md)
property in block.json._

 * **border**: `.wp-block-list:not(.wp-block-list .wp-block-list)`
 * **dimensions**: `.wp-block-list:not(.wp-block-list .wp-block-list)`
 * **shadow**: `.wp-block-list:not(.wp-block-list .wp-block-list)`

## Block Markup
This is a [**hybrid block**](../../../getting-started/fundamentals/static-dynamic-rendering.md).
It saves static markup that the server may enhance during rendering.

```html
<!-- wp:list {"ordered":false,"values":""} -->
<!-- Content... -->
<!-- /wp:list -->
```

## Source
 * [block.json](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/list/block.json)
   ([reference](../../block-api/block-metadata.md))
 * [Source directory](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/list/)
   — browse the `edit` and `save` source files, `index.php`, and more.
