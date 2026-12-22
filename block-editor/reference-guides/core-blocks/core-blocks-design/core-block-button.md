---
title: "Button"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-design/core-block-button/"
order: 83
depth: 3
last_modified: "October 14, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/packages/block-library/src/button/README.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-design/core-block-accordion/"
next: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-design/core-block-buttons/"
---
# Button

 Prompt visitors to take action with a button-style link.

 * **Name:** `core/button`
 * **Category:** [design](index.md)
 * **API Version:** [3](../../block-api/block-api-versions/index.md)
 * **Block Type:** [Hybrid](../../../getting-started/fundamentals/static-dynamic-rendering.md)
   (static save + server enhancements)
 * **Keywords:** `link`

## Block Relationships
**[Parent](../../block-api/block-metadata.md#parent)
blocks (direct):**
 – [`core/buttons`](core-block-buttons.md)

## Attributes
_Defined via the [`attributes`](../../block-api/block-attributes.md)
property in block.json._

| Attribute         | [Type](../../block-api/block-attributes.md#type-validation) | [Default](../../block-api/block-attributes.md#default-value) | Description |
| ---               | --- | --- | --- |
| `tagName`         | `string` | `"a"` | [Enum](../../block-api/block-attributes.md#enum-validation): `a`, `button` |
| `type`            | `string` | `"button"` | — |
| `url`             | `string` | — | [Source](../../block-api/block-attributes.md#value-source): `attribute`. [Selector](../../block-api/block-attributes.md#value-source): `a`. [HTML attr](../../block-api/block-attributes.md#attribute-source): `href`. [Role](../../block-api/block-attributes.md#role): `content` |
| `title`           | `string` | — | [Source](../../block-api/block-attributes.md#value-source): `attribute`. [Selector](../../block-api/block-attributes.md#value-source): `a,button`. [HTML attr](../../block-api/block-attributes.md#attribute-source): `title`. [Role](../../block-api/block-attributes.md#role): `content` |
| `text`            | `rich-text` | — | [Source](../../block-api/block-attributes.md#value-source): `rich-text`. [Selector](../../block-api/block-attributes.md#value-source): `a,button`. [Role](../../block-api/block-attributes.md#role): `content` |
| `linkTarget`      | `string` | — | [Source](../../block-api/block-attributes.md#value-source): `attribute`. [Selector](../../block-api/block-attributes.md#value-source): `a`. [HTML attr](../../block-api/block-attributes.md#attribute-source): `target`. [Role](../../block-api/block-attributes.md#role): `content` |
| `rel`             | `string` | — | [Source](../../block-api/block-attributes.md#value-source): `attribute`. [Selector](../../block-api/block-attributes.md#value-source): `a`. [HTML attr](../../block-api/block-attributes.md#attribute-source): `rel`. [Role](../../block-api/block-attributes.md#role): `content` |
| `placeholder`     | `string` | — | — |
| `backgroundColor` | `string` | — | — |
| `textColor`       | `string` | — | — |
| `gradient`        | `string` | — | — |

## Supports
_Defined via the [`supports`](../../block-api/block-supports.md)
property in block.json._

 * [`anchor`](../../block-api/block-supports.md#anchor):
   `true`
 * [`splitting`](../../block-api/block-supports.md#splitting):
   `true`
 * [`align`](../../block-api/block-supports.md#align):
   `false`
 * [`alignWide`](../../block-api/block-supports.md#alignwide):
   `false`
 * [`background`](../../block-api/block-supports.md#background):
    - `backgroundImage`: `true`
    - `backgroundSize`: `true`
    - `gradient`: `true`
 * [`color`](../../block-api/block-supports.md#color):
    - [`gradients`](../../block-api/block-supports.md#color-gradients):
      `true`
 * [`dimensions`](../../block-api/block-supports.md#dimensions):
    - `width`: `true`
 * [`typography`](../../block-api/block-supports.md#typography):
    - [`fontSize`](../../block-api/block-supports.md#typography-fontsize):
      `true`
    - [`lineHeight`](../../block-api/block-supports.md#typography-lineheight):
      `true`
    - [`textAlign`](../../block-api/block-supports.md#typography-textalign):
      `true`
 * [`reusable`](../../block-api/block-supports.md#reusable):
   `false`
 * [`shadow`](../../block-api/block-supports.md#shadow):
   `true`
 * [`spacing`](../../block-api/block-supports.md#spacing):
    - `padding`: `["horizontal","vertical"]`
 * [`interactivity`](../../block-api/block-supports.md#interactivity):
    - `clientNavigation`: `true`

## Block Styles
_Defined via the [`styles`](../../block-api/block-styles.md)
property in block.json._

| Style Name | Label   | Default |
| ---        | ---     | --- |
| `fill`     | Fill    | Yes |
| `outline`  | Outline | No |

## CSS Selectors
_Defined via the [`selectors`](../../block-api/block-selectors.md)
property in block.json._

 * **root**: `.wp-block-button .wp-block-button__link`
 * **typography**:
    - writingMode: `.wp-block-button`
 * **dimensions**:
    - root: `.wp-block-button`
    - width: `.wp-block-button`

## Block Markup
This is a [**hybrid block**](../../../getting-started/fundamentals/static-dynamic-rendering.md).
It saves static markup that the server may enhance during rendering.

```html
<!-- wp:button {"tagName":"a","type":"button"} -->
<!-- Content... -->
<!-- /wp:button -->
```

## Source
 * [block.json](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/button/block.json)
   ([reference](../../block-api/block-metadata.md))
 * [Source directory](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/button/)
   — browse the `edit` and `save` source files, `index.php`, and more.
