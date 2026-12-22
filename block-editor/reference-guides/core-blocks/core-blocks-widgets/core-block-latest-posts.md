---
title: "Latest Posts"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-widgets/core-block-latest-posts/"
order: 200
depth: 3
last_modified: "December 21, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/packages/block-library/src/latest-posts/README.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-widgets/core-block-latest-comments/"
next: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-widgets/core-block-page-list-item/"
---
# Latest Posts

 Display a list of your most recent posts.

 * **Name:** `core/latest-posts`
 * **Category:** [widgets](index.md)
 * **API Version:** [3](../../block-api/block-api-versions/index.md)
 * **Block Type:** [Dynamic](../../../getting-started/fundamentals/static-dynamic-rendering.md)
   (server-rendered)
 * **Keywords:** `recent posts`

## Attributes
_Defined via the [`attributes`](../../block-api/block-attributes.md)
property in block.json._

| Attribute                 | [Type](../../block-api/block-attributes.md#type-validation) | [Default](../../block-api/block-attributes.md#default-value) | Description |
| ---                       | --- | --- | --- |
| `categories`              | `array` | — | — |
| `selectedAuthor`          | `number` | — | — |
| `postsToShow`             | `number` | `5` | — |
| `displayPostContent`      | `boolean` | `false` | — |
| `displayPostContentRadio` | `string` | `"excerpt"` | — |
| `excerptLength`           | `number` | `55` | — |
| `displayAuthor`           | `boolean` | `false` | — |
| `displayPostDate`         | `boolean` | `false` | — |
| `order`                   | `string` | `"desc"` | — |
| `orderBy`                 | `string` | `"date"` | — |
| `displayFeaturedImage`    | `boolean` | `false` | — |
| `featuredImageAlign`      | `string` | — | [Enum](../../block-api/block-attributes.md#enum-validation): `left`, `center`, `right` |
| `featuredImageSizeSlug`   | `string` | `"thumbnail"` | — |
| `featuredImageSizeWidth`  | `number` | `null` | — |
| `featuredImageSizeHeight` | `number` | `null` | — |
| `addLinkToFeaturedImage`  | `boolean` | `false` | — |

## Supports
_Defined via the [`supports`](../../block-api/block-supports.md)
property in block.json._

 * [`anchor`](../../block-api/block-supports.md#anchor):
   `true`
 * [`align`](../../block-api/block-supports.md#align):
   `true`
 * [`html`](../../block-api/block-supports.md#html):
   `false`
 * [`layout`](../../block-api/block-supports.md#layout):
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
    - `blockGap`: `{"__experimentalDefault":"1.25em"}`
 * [`typography`](../../block-api/block-supports.md#typography):
    - [`fontSize`](../../block-api/block-supports.md#typography-fontsize):
      `true`
    - [`lineHeight`](../../block-api/block-supports.md#typography-lineheight):
      `true`
 * [`shadow`](../../block-api/block-supports.md#shadow):
   `true`
 * [`interactivity`](../../block-api/block-supports.md#interactivity):
    - `clientNavigation`: `true`

## Block Markup
This is a [**dynamic block**](../../../getting-started/fundamentals/static-dynamic-rendering.md).
It is rendered on the server and does not save HTML in post content.

In post content, it is stored as a block comment:

```html
<!-- wp:core/latest-posts {"postsToShow":5,"displayAuthor":false,"displayPostDate":false} /-->
```

## Source
 * [block.json](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/latest-posts/block.json)
   ([reference](../../block-api/block-metadata.md))
 * [Source directory](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/latest-posts/)
   — browse the `edit` and `save` source files, `index.php`, and more.
