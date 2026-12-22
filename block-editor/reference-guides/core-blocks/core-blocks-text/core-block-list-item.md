---
title: "List Item"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-text/core-block-list-item/"
order: 128
depth: 3
last_modified: "December 21, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/packages/block-library/src/list-item/README.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-text/core-block-heading/"
next: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-text/core-block-list/"
---
# List Item

 An individual item within a list.

 * **Name:** `core/list-item`
 * **Category:** [text](index.md)
 * **API Version:** [3](../../block-api/block-api-versions/index.md)
 * **Block Type:** [Static](../../../getting-started/fundamentals/static-dynamic-rendering.md)
   (saved in post content)

## Block Relationships
**[Parent](../../block-api/block-metadata.md#parent)
blocks (direct):**
 – [`core/list`](core-block-list.md)

**[Allowed](../../block-api/block-metadata.md#allowed-blocks)
inner blocks:**
 – [`core/list`](core-block-list.md)

## Attributes
_Defined via the [`attributes`](../../block-api/block-attributes.md)
property in block.json._

| Attribute     | [Type](../../block-api/block-attributes.md#type-validation) | [Default](../../block-api/block-attributes.md#default-value) | Description |
| ---           | --- | --- | --- |
| `placeholder` | `string` | — | — |
| `content`     | `rich-text` | — | [Source](../../block-api/block-attributes.md#value-source): `rich-text`. [Selector](../../block-api/block-attributes.md#value-source): `li`. [Role](../../block-api/block-attributes.md#role): `content` |

## Supports
_Defined via the [`supports`](../../block-api/block-supports.md)
property in block.json._

 * [`anchor`](../../block-api/block-supports.md#anchor):
   `true`
 * [`html`](../../block-api/block-supports.md#html):
   `false`
 * [`className`](../../block-api/block-supports.md#classname):
   `false`
 * [`splitting`](../../block-api/block-supports.md#splitting):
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
    - [`background`](../../block-api/block-supports.md#color-background):
      `true`
 * [`spacing`](../../block-api/block-supports.md#spacing):
    - `margin`: `true`
    - `padding`: `true`
 * [`shadow`](../../block-api/block-supports.md#shadow):
   `true`
 * [`typography`](../../block-api/block-supports.md#typography):
    - [`fontSize`](../../block-api/block-supports.md#typography-fontsize):
      `true`
    - [`lineHeight`](../../block-api/block-supports.md#typography-lineheight):
      `true`
 * [`interactivity`](../../block-api/block-supports.md#interactivity):
    - `clientNavigation`: `true`

## CSS Selectors
_Defined via the [`selectors`](../../block-api/block-selectors.md)
property in block.json._

 * **root**: `.wp-block-list > li`
 * **border**: `.wp-block-list:not(.wp-block-list .wp-block-list) > li`
 * **shadow**: `.wp-block-list:not(.wp-block-list .wp-block-list) > li`

## Block Markup
This is a [**static block**](../../../getting-started/fundamentals/static-dynamic-rendering.md).
The markup is saved directly in the post content.

```html
<!-- wp:list-item -->
<li>Text & Headings</li>
<!-- /wp:list-item -->
```

## Source
 * [block.json](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/list-item/block.json)
   ([reference](../../block-api/block-metadata.md))
 * [Source directory](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/list-item/)
   — browse the `edit` and `save` source files, `index.php`, and more.
