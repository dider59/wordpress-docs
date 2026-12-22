---
title: "Details"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-text/core-block-details/"
order: 124
depth: 3
last_modified: "December 21, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/packages/block-library/src/details/README.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-text/core-block-description-term/"
next: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-text/core-block-footnotes/"
---
# Details

 Hide and show additional content.

 * **Name:** `core/details`
 * **Category:** [text](index.md)
 * **API Version:** [3](../../block-api/block-api-versions/index.md)
 * **Block Type:** [Hybrid](../../../getting-started/fundamentals/static-dynamic-rendering.md)
   (static save + server enhancements)
 * **Keywords:** `summary`, `toggle`, `disclosure`

## Attributes
_Defined via the [`attributes`](../../block-api/block-attributes.md)
property in block.json._

| Attribute     | [Type](../../block-api/block-attributes.md#type-validation) | [Default](../../block-api/block-attributes.md#default-value) | Description |
| ---           | --- | --- | --- |
| `showContent` | `boolean` | `false` | — |
| `summary`     | `rich-text` | — | [Source](../../block-api/block-attributes.md#value-source): `rich-text`. [Selector](../../block-api/block-attributes.md#value-source): `summary`. [Role](../../block-api/block-attributes.md#role): `content` |
| `name`        | `string` | — | [Source](../../block-api/block-attributes.md#value-source): `attribute`. [Selector](../../block-api/block-attributes.md#value-source): `.wp-block-details`. [HTML attr](../../block-api/block-attributes.md#attribute-source): `name` |
| `placeholder` | `string` | — | — |

## Supports
_Defined via the [`supports`](../../block-api/block-supports.md)
property in block.json._

 * [`align`](../../block-api/block-supports.md#align):
   `"wide"`, `"full"`
 * [`anchor`](../../block-api/block-supports.md#anchor):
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
    - [`heading`](../../block-api/block-supports.md#color-heading):
      `true`
    - [`button`](../../block-api/block-supports.md#color-button):
      `true`
 * [`html`](../../block-api/block-supports.md#html):
   `false`
 * [`shadow`](../../block-api/block-supports.md#shadow):
   `true`
 * [`spacing`](../../block-api/block-supports.md#spacing):
    - `margin`: `true`
    - `padding`: `true`
    - `blockGap`: `true`
 * [`dimensions`](../../block-api/block-supports.md#dimensions):
    - `minWidth`: `true`
 * [`typography`](../../block-api/block-supports.md#typography):
    - [`fontSize`](../../block-api/block-supports.md#typography-fontsize):
      `true`
    - [`lineHeight`](../../block-api/block-supports.md#typography-lineheight):
      `true`
 * [`layout`](../../block-api/block-supports.md#layout):
    - [`allowEditing`](../../block-api/block-supports.md#layout-allowediting):
      `false`
 * [`interactivity`](../../block-api/block-supports.md#interactivity):
    - `clientNavigation`: `true`
 * [`allowedBlocks`](../../block-api/block-supports.md#allowedblocks):
   `true`

## Block Markup
This is a [**hybrid block**](../../../getting-started/fundamentals/static-dynamic-rendering.md).
It saves static markup that the server may enhance during rendering.

```html
<!-- wp:details {"summary":"Details Summary"} -->
<details class="wp-block-details"><summary>Details Summary</summary>
    <!-- wp:paragraph {"placeholder":"Type / to add a hidden block"} -->
    <p>Details Content</p>
    <!-- /wp:paragraph -->
</details>
<!-- /wp:details -->
```

## Source
 * [block.json](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/details/block.json)
   ([reference](../../block-api/block-metadata.md))
 * [Source directory](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/details/)
   — browse the `edit` and `save` source files, `index.php`, and more.
