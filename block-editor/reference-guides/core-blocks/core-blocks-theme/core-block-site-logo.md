---
title: "Site Logo"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-theme/core-block-site-logo/"
order: 181
depth: 3
last_modified: "December 21, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/packages/block-library/src/site-logo/README.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-theme/core-block-read-more/"
next: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-theme/core-block-site-tagline/"
---
# Site Logo

 Display an image to represent this site. Update this block and the changes apply
everywhere.

 * **Name:** `core/site-logo`
 * **Category:** [theme](index.md)
 * **API Version:** [3](../../block-api/block-api-versions/index.md)
 * **Block Type:** [Dynamic](../../../getting-started/fundamentals/static-dynamic-rendering.md)
   (server-rendered)

## Attributes
_Defined via the [`attributes`](../../block-api/block-attributes.md)
property in block.json._

| Attribute        | [Type](../../block-api/block-attributes.md#type-validation) | [Default](../../block-api/block-attributes.md#default-value) | Description |
| ---              | --- | --- | --- |
| `width`          | `number` | — | — |
| `isLink`         | `boolean` | `true` | [Role](../../block-api/block-attributes.md#role): `content` |
| `linkTarget`     | `string` | `"_self"` | [Role](../../block-api/block-attributes.md#role): `content` |
| `shouldSyncIcon` | `boolean` | — | — |

## Supports
_Defined via the [`supports`](../../block-api/block-supports.md)
property in block.json._

 * [`anchor`](../../block-api/block-supports.md#anchor):
   `true`
 * [`html`](../../block-api/block-supports.md#html):
   `false`
 * [`align`](../../block-api/block-supports.md#align):
   `true`
 * [`alignWide`](../../block-api/block-supports.md#alignwide):
   `false`
 * [`color`](../../block-api/block-supports.md#color):
    - [`text`](../../block-api/block-supports.md#color-text):
      `false`
    - [`background`](../../block-api/block-supports.md#color-background):
      `false`
 * [`spacing`](../../block-api/block-supports.md#spacing):
    - `margin`: `true`
    - `padding`: `true`
 * [`shadow`](../../block-api/block-supports.md#shadow):
   `true`
 * [`interactivity`](../../block-api/block-supports.md#interactivity):
    - `clientNavigation`: `true`
 * [`filter`](../../block-api/block-supports.md#filter):
    - [`duotone`](../../block-api/block-supports.md#filter-duotone):
      `true`

## Block Styles
_Defined via the [`styles`](../../block-api/block-styles.md)
property in block.json._

| Style Name | Label   | Default |
| ---        | ---     | --- |
| `default`  | Default | Yes |
| `rounded`  | Rounded | No |

## CSS Selectors
_Defined via the [`selectors`](../../block-api/block-selectors.md)
property in block.json._

 * **border**: `.wp-block-site-logo img, .wp-block-site-logo .components-placeholder`
 * **shadow**: `.wp-block-site-logo img, .wp-block-site-logo .components-placeholder`
 * **filter**:
    - duotone: `.wp-block-site-logo img, .wp-block-site-logo .components-placeholder__illustration, .wp-block-site-logo .components-placeholder::before`

## Block Markup
This is a [**dynamic block**](../../../getting-started/fundamentals/static-dynamic-rendering.md).
It is rendered on the server and does not save HTML in post content.

In post content, it is stored as a block comment:

```html
<!-- wp:site-logo /-->
```

## Source
 * [block.json](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/site-logo/block.json)
   ([reference](../../block-api/block-metadata.md))
 * [Source directory](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/site-logo/)
   — browse the `edit` and `save` source files, `index.php`, and more.
