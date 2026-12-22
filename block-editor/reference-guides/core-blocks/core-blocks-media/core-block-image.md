---
title: "Image"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-media/core-block-image/"
order: 112
depth: 3
last_modified: "December 21, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/packages/block-library/src/image/README.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-media/core-block-icon/"
next: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-media/core-block-media-text/"
---
# Image

 Insert an image to make a visual statement.

 * **Name:** `core/image`
 * **Category:** [media](index.md)
 * **API Version:** [3](../../block-api/block-api-versions/index.md)
 * **Block Type:** [Hybrid](../../../getting-started/fundamentals/static-dynamic-rendering.md)
   (static save + server enhancements)
 * **Keywords:** `img`, `photo`, `picture`

## Attributes
_Defined via the [`attributes`](../../block-api/block-attributes.md)
property in block.json._

| Attribute         | [Type](../../block-api/block-attributes.md#type-validation) | [Default](../../block-api/block-attributes.md#default-value) | Description |
| ---               | --- | --- | --- |
| `blob`            | `string` | — | [Role](../../block-api/block-attributes.md#role): `local` |
| `url`             | `string` | — | [Source](../../block-api/block-attributes.md#value-source): `attribute`. [Selector](../../block-api/block-attributes.md#value-source): `img`. [HTML attr](../../block-api/block-attributes.md#attribute-source): `src`. [Role](../../block-api/block-attributes.md#role): `content` |
| `alt`             | `string` | `""` | [Source](../../block-api/block-attributes.md#value-source): `attribute`. [Selector](../../block-api/block-attributes.md#value-source): `img`. [HTML attr](../../block-api/block-attributes.md#attribute-source): `alt`. [Role](../../block-api/block-attributes.md#role): `content` |
| `caption`         | `rich-text` | — | [Source](../../block-api/block-attributes.md#value-source): `rich-text`. [Selector](../../block-api/block-attributes.md#value-source): `figcaption`. [Role](../../block-api/block-attributes.md#role): `content` |
| `captionPosition` | `string` | — | [Enum](../../block-api/block-attributes.md#enum-validation): `overlay`, `outside` |
| `lightbox`        | `object` | — | — |
| `title`           | `string` | — | [Source](../../block-api/block-attributes.md#value-source): `attribute`. [Selector](../../block-api/block-attributes.md#value-source): `img`. [HTML attr](../../block-api/block-attributes.md#attribute-source): `title`. [Role](../../block-api/block-attributes.md#role): `content` |
| `href`            | `string` | — | [Source](../../block-api/block-attributes.md#value-source): `attribute`. [Selector](../../block-api/block-attributes.md#value-source): `figure > a`. [HTML attr](../../block-api/block-attributes.md#attribute-source): `href`. [Role](../../block-api/block-attributes.md#role): `content` |
| `rel`             | `string` | — | [Source](../../block-api/block-attributes.md#value-source): `attribute`. [Selector](../../block-api/block-attributes.md#value-source): `figure > a`. [HTML attr](../../block-api/block-attributes.md#attribute-source): `rel` |
| `linkClass`       | `string` | — | [Source](../../block-api/block-attributes.md#value-source): `attribute`. [Selector](../../block-api/block-attributes.md#value-source): `figure > a`. [HTML attr](../../block-api/block-attributes.md#attribute-source): `class` |
| `id`              | `number` | — | [Role](../../block-api/block-attributes.md#role): `content` |
| `width`           | `string` | — | — |
| `height`          | `string` | — | — |
| `aspectRatio`     | `string` | — | — |
| `scale`           | `string` | — | — |
| `focalPoint`      | `object` | — | — |
| `sizeSlug`        | `string` | — | — |
| `linkDestination` | `string` | — | — |
| `linkTarget`      | `string` | — | [Source](../../block-api/block-attributes.md#value-source): `attribute`. [Selector](../../block-api/block-attributes.md#value-source): `figure > a`. [HTML attr](../../block-api/block-attributes.md#attribute-source): `target` |
| `isDecorative`    | `boolean` | `false` | — |

## Supports
_Defined via the [`supports`](../../block-api/block-supports.md)
property in block.json._

 * [`interactivity`](../../block-api/block-supports.md#interactivity):
   `true`
 * [`align`](../../block-api/block-supports.md#align):
   `"left"`, `"center"`, `"right"`, `"wide"`, `"full"`
 * [`anchor`](../../block-api/block-supports.md#anchor):
   `true`
 * [`color`](../../block-api/block-supports.md#color):
    - [`text`](../../block-api/block-supports.md#color-text):
      `false`
    - [`background`](../../block-api/block-supports.md#color-background):
      `false`
 * [`filter`](../../block-api/block-supports.md#filter):
    - [`duotone`](../../block-api/block-supports.md#filter-duotone):
      `true`
 * [`spacing`](../../block-api/block-supports.md#spacing):
    - `margin`: `true`
 * [`shadow`](../../block-api/block-supports.md#shadow):
   `true`
 * [`transform`](../../block-api/block-supports.md#transform):
    - `rotate`: `true`
    - `translate`: `true`
    - `scale`: `true`
    - `fitContent`: `true`

## Context
_Defined via the [`usesContext` and `providesContext`](../../block-api/block-context.md)
properties in block.json._

**Uses context:**

 * `allowResize`
 * `imageCrop`
 * `fixedHeight`
 * `navigationButtonType`
 * `postId`
 * `postType`
 * `queryId`
 * `galleryId`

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

 * **dimensions**: `.wp-block-image img, .wp-block-image .components-placeholder`
 * **border**: `.wp-block-image img, .wp-block-image .wp-block-image__crop-area, .wp-block-image .components-placeholder`
 * **shadow**: `.wp-block-image img, .wp-block-image .wp-block-image__crop-area, .wp-block-image .components-placeholder`
 * **filter**:
    - duotone: `.wp-block-image img, .wp-block-image .components-placeholder`

## Block Markup
This is a [**hybrid block**](../../../getting-started/fundamentals/static-dynamic-rendering.md).
It saves static markup that the server may enhance during rendering.

```html
<!-- wp:core/image -->
<figure class="wp-block-image"><img src="data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAACklEQVR4nGMAAQAABQABDQottAAAAABJRU5ErkJggg==" alt="" /></figure>
<!-- /wp:core/image -->
```

## Source
 * [block.json](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/image/block.json)
   ([reference](../../block-api/block-metadata.md))
 * [Source directory](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/image/)
   — browse the `edit` and `save` source files, `index.php`, and more.

## Caption position
Standalone Image blocks show captions outside the image by default. An Image inside
a Gallery inherits the Gallery’s caption position, including viewport overrides.
Set `captionPosition` on an Image to override the Gallery, or set it inside a viewport
style such as `style['@mobile']` to override the position only at that viewport.
Resetting a viewport override restores the Image’s base setting or the Gallery’s
position for that viewport.

Images with a custom border or the Rounded block style display their captions outside
the image.
