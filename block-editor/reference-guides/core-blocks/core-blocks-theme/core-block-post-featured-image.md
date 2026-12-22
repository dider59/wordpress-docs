---
title: "Featured Image"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-theme/core-block-post-featured-image/"
order: 166
depth: 3
last_modified: "December 21, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/packages/block-library/src/post-featured-image/README.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-theme/core-block-post-excerpt/"
next: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-theme/core-block-post-navigation-link/"
---
# Featured Image

 Display a post’s featured image.

 * **Name:** `core/post-featured-image`
 * **Category:** [theme](index.md)
 * **API Version:** [3](../../block-api/block-api-versions/index.md)
 * **Block Type:** [Dynamic](../../../getting-started/fundamentals/static-dynamic-rendering.md)
   (server-rendered)

## Attributes
_Defined via the [`attributes`](../../block-api/block-attributes.md)
property in block.json._

| Attribute               | [Type](../../block-api/block-attributes.md#type-validation) | [Default](../../block-api/block-attributes.md#default-value) | Description |
| ---                     | --- | --- | --- |
| `isLink`                | `boolean` | `false` | [Role](../../block-api/block-attributes.md#role): `content` |
| `aspectRatio`           | `string` | — | — |
| `width`                 | `string` | — | — |
| `height`                | `string` | — | — |
| `scale`                 | `string` | `"cover"` | — |
| `sizeSlug`              | `string` | — | — |
| `rel`                   | `string` | `""` | [HTML attr](../../block-api/block-attributes.md#attribute-source): `rel`. [Role](../../block-api/block-attributes.md#role): `content` |
| `linkTarget`            | `string` | `"_self"` | [Role](../../block-api/block-attributes.md#role): `content` |
| `overlayColor`          | `string` | — | — |
| `customOverlayColor`    | `string` | — | — |
| `dimRatio`              | `number` | `0` | — |
| `gradient`              | `string` | — | — |
| `customGradient`        | `string` | — | — |
| `useFirstImageFromPost` | `boolean` | `false` | — |

## Supports
_Defined via the [`supports`](../../block-api/block-supports.md)
property in block.json._

 * [`anchor`](../../block-api/block-supports.md#anchor):
   `true`
 * [`align`](../../block-api/block-supports.md#align):
   `"left"`, `"right"`, `"center"`, `"wide"`, `"full"`
 * [`color`](../../block-api/block-supports.md#color):
    - [`text`](../../block-api/block-supports.md#color-text):
      `false`
    - [`background`](../../block-api/block-supports.md#color-background):
      `false`
 * [`filter`](../../block-api/block-supports.md#filter):
    - [`duotone`](../../block-api/block-supports.md#filter-duotone):
      `true`
 * [`shadow`](../../block-api/block-supports.md#shadow):
   `true`
 * [`html`](../../block-api/block-supports.md#html):
   `false`
 * [`spacing`](../../block-api/block-supports.md#spacing):
    - `margin`: `true`
    - `padding`: `true`
 * [`interactivity`](../../block-api/block-supports.md#interactivity):
    - `clientNavigation`: `true`

## Context
_Defined via the [`usesContext` and `providesContext`](../../block-api/block-context.md)
properties in block.json._

**Uses context:**

 * `postId`
 * `postType`
 * `queryId`

## CSS Selectors
_Defined via the [`selectors`](../../block-api/block-selectors.md)
property in block.json._

 * **dimensions**: `.wp-block-post-featured-image img`
 * **border**: `.wp-block-post-featured-image img, .wp-block-post-featured-image .block-editor-media-placeholder, .wp-block-post-featured-image .wp-block-post-featured-image__overlay`
 * **shadow**: `.wp-block-post-featured-image img, .wp-block-post-featured-image .components-placeholder`
 * **filter**:
    - duotone: `.wp-block-post-featured-image img, .wp-block-post-featured-image .wp-block-post-featured-image__placeholder, .wp-block-post-featured-image .components-placeholder__illustration, .wp-block-post-featured-image .components-placeholder::before`

## Block Markup
This is a [**dynamic block**](../../../getting-started/fundamentals/static-dynamic-rendering.md).
It is rendered on the server and does not save HTML in post content.

In post content, it is stored as a block comment:

```html
<!-- wp:post-featured-image /-->
```

## Source
 * [block.json](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/post-featured-image/block.json)
   ([reference](../../block-api/block-metadata.md))
 * [Source directory](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/post-featured-image/)
   — browse the `edit` and `save` source files, `index.php`, and more.
