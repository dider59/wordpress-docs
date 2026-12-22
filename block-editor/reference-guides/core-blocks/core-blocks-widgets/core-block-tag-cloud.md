---
title: "Tag Cloud"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-widgets/core-block-tag-cloud/"
order: 208
depth: 3
last_modified: "December 21, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/packages/block-library/src/tag-cloud/README.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-widgets/core-block-social-links/"
next: "https://developer.wordpress.org/block-editor/reference-guides/filters/"
---
# Tag Cloud

 A cloud of popular keywords, each sized by how often it appears.

 * **Name:** `core/tag-cloud`
 * **Category:** [widgets](index.md)
 * **API Version:** [3](../../block-api/block-api-versions/index.md)
 * **Block Type:** [Dynamic](../../../getting-started/fundamentals/static-dynamic-rendering.md)
   (server-rendered)

## Attributes
_Defined via the [`attributes`](../../block-api/block-attributes.md)
property in block.json._

| Attribute          | [Type](../../block-api/block-attributes.md#type-validation) | [Default](../../block-api/block-attributes.md#default-value) | Description |
| ---                | --- | --- | --- |
| `numberOfTags`     | `number` | `45` | — |
| `taxonomy`         | `string` | `"post_tag"` | — |
| `showTagCounts`    | `boolean` | `false` | — |
| `smallestFontSize` | `string` | `"8pt"` | — |
| `largestFontSize`  | `string` | `"22pt"` | — |

## Supports
_Defined via the [`supports`](../../block-api/block-supports.md)
property in block.json._

 * [`anchor`](../../block-api/block-supports.md#anchor):
   `true`
 * [`background`](../../block-api/block-supports.md#background):
    - `backgroundImage`: `true`
    - `backgroundSize`: `true`
    - `gradient`: `true`
 * [`html`](../../block-api/block-supports.md#html):
   `false`
 * [`align`](../../block-api/block-supports.md#align):
   `true`
 * [`color`](../../block-api/block-supports.md#color):
    - [`background`](../../block-api/block-supports.md#color-background):
      `true`
    - [`link`](../../block-api/block-supports.md#color-link):
      `true`
    - [`text`](../../block-api/block-supports.md#color-text):
      `false`
 * [`shadow`](../../block-api/block-supports.md#shadow):
   `true`
 * [`spacing`](../../block-api/block-supports.md#spacing):
    - `margin`: `true`
    - `padding`: `true`
 * [`typography`](../../block-api/block-supports.md#typography):
    - [`lineHeight`](../../block-api/block-supports.md#typography-lineheight):
      `true`
 * [`interactivity`](../../block-api/block-supports.md#interactivity):
    - `clientNavigation`: `true`

## Block Styles
_Defined via the [`styles`](../../block-api/block-styles.md)
property in block.json._

| Style Name | Label   | Default |
| ---        | ---     | --- |
| `default`  | Default | Yes |
| `outline`  | Outline | No |

## Block Markup
This is a [**dynamic block**](../../../getting-started/fundamentals/static-dynamic-rendering.md).
It is rendered on the server and does not save HTML in post content.

In post content, it is stored as a block comment:

```html
<!-- wp:tag-cloud {"taxonomy":"category"} /-->
```

## Source
 * [block.json](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/tag-cloud/block.json)
   ([reference](../../block-api/block-metadata.md))
 * [Source directory](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/tag-cloud/)
   — browse the `edit` and `save` source files, `index.php`, and more.
