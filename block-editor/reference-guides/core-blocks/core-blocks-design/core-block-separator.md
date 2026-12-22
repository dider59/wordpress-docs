---
title: "Separator"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-design/core-block-separator/"
order: 95
depth: 3
last_modified: "December 21, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/packages/block-library/src/separator/README.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-design/core-block-nextpage/"
next: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-design/core-block-spacer/"
---
# Separator

 Create a break between ideas or sections with a horizontal separator.

 * **Name:** `core/separator`
 * **Category:** [design](index.md)
 * **API Version:** [3](../../block-api/block-api-versions/index.md)
 * **Block Type:** [Static](../../../getting-started/fundamentals/static-dynamic-rendering.md)
   (saved in post content)
 * **Keywords:** `horizontal-line`, `hr`, `divider`

## Attributes
_Defined via the [`attributes`](../../block-api/block-attributes.md)
property in block.json._

| Attribute | [Type](../../block-api/block-attributes.md#type-validation) | [Default](../../block-api/block-attributes.md#default-value) | Description |
| ---       | --- | --- | --- |
| `opacity` | `string` | `"alpha-channel"` | — |
| `tagName` | `string` | `"hr"` | [Enum](../../block-api/block-attributes.md#enum-validation): `hr`, `div` |

## Supports
_Defined via the [`supports`](../../block-api/block-supports.md)
property in block.json._

 * [`anchor`](../../block-api/block-supports.md#anchor):
   `true`
 * [`align`](../../block-api/block-supports.md#align):
   `"center"`, `"wide"`, `"full"`
 * [`color`](../../block-api/block-supports.md#color):
    - [`enableContrastChecker`](../../block-api/block-supports.md#color-enablecontrastchecker):
      `false`
    - [`gradients`](../../block-api/block-supports.md#color-gradients):
      `true`
    - [`background`](../../block-api/block-supports.md#color-background):
      `true`
    - [`text`](../../block-api/block-supports.md#color-text):
      `false`
 * [`spacing`](../../block-api/block-supports.md#spacing):
    - `margin`: `["top","bottom"]`
 * [`interactivity`](../../block-api/block-supports.md#interactivity):
    - `clientNavigation`: `true`

## Block Styles
_Defined via the [`styles`](../../block-api/block-styles.md)
property in block.json._

| Style Name | Label     | Default |
| ---        | ---       | --- |
| `default`  | Default   | Yes |
| `wide`     | Wide Line | No |
| `dots`     | Dots      | No |

## Block Markup
This is a [**static block**](../../../getting-started/fundamentals/static-dynamic-rendering.md).
The markup is saved directly in the post content.

```html
<!-- wp:separator -->
<hr class="wp-block-separator has-alpha-channel-opacity"/>
<!-- /wp:separator -->
```

## Source
 * [block.json](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/separator/block.json)
   ([reference](../../block-api/block-metadata.md))
 * [Source directory](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/separator/)
   — browse the `edit` and `save` source files, `index.php`, and more.
