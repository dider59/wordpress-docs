---
title: "Gallery"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-media/core-block-gallery/"
order: 110
depth: 3
last_modified: "December 21, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/packages/block-library/src/gallery/README.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-media/core-block-file/"
next: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-media/core-block-icon/"
---
# Gallery

 Display multiple images in a rich gallery.

 * **Name:** `core/gallery`
 * **Category:** [media](index.md)
 * **API Version:** [3](../../block-api/block-api-versions/index.md)
 * **Block Type:** [Hybrid](../../../getting-started/fundamentals/static-dynamic-rendering.md)
   (static save + server enhancements)
 * **Keywords:** `images`, `photos`

## Block Relationships
**[Allowed](../../block-api/block-metadata.md#allowed-blocks)
inner blocks:**
 – [`core/image`](core-block-image.md)

## Attributes
_Defined via the [`attributes`](../../block-api/block-attributes.md)
property in block.json._

| Attribute              | [Type](../../block-api/block-attributes.md#type-validation) | [Default](../../block-api/block-attributes.md#default-value) | Description |
| ---                    | --- | --- | --- |
| `images`               | `array` | `[]` | [Source](../../block-api/block-attributes.md#value-source): `query`. [Selector](../../block-api/block-attributes.md#value-source): `.blocks-gallery-item` |
| `ids`                  | `array` | `[]` | — |
| `dynamicContent`       | `object` | — | — |
| `navigationButtonType` | `string` | `"icon"` | [Enum](../../block-api/block-attributes.md#enum-validation): `icon`, `text`, `both` |
| `shortCodeTransforms`  | `array` | `[]` | — |
| `columns`              | `number` | — | — |
| `caption`              | `rich-text` | — | [Source](../../block-api/block-attributes.md#value-source): `rich-text`. [Selector](../../block-api/block-attributes.md#value-source): `.blocks-gallery-caption`. [Role](../../block-api/block-attributes.md#role): `content` |
| `captionPosition`      | `string` | — | [Enum](../../block-api/block-attributes.md#enum-validation): `overlay`, `outside` |
| `imageCrop`            | `boolean` | `true` | — |
| `randomOrder`          | `boolean` | `false` | — |
| `fixedHeight`          | `boolean` | `true` | — |
| `linkTarget`           | `string` | — | — |
| `linkTo`               | `string` | — | — |
| `sizeSlug`             | `string` | `"large"` | — |
| `allowResize`          | `boolean` | `false` | — |
| `aspectRatio`          | `string` | `"auto"` | — |

## Supports
_Defined via the [`supports`](../../block-api/block-supports.md)
property in block.json._

 * [`anchor`](../../block-api/block-supports.md#anchor):
   `true`
 * [`align`](../../block-api/block-supports.md#align):
   `true`
 * [`background`](../../block-api/block-supports.md#background):
    - `backgroundImage`: `true`
    - `backgroundSize`: `true`
    - `gradient`: `true`
 * [`html`](../../block-api/block-supports.md#html):
   `false`
 * `units`: `"px"`, `"em"`, `"rem"`, `"vh"`, `"vw"`
 * [`spacing`](../../block-api/block-supports.md#spacing):
    - `margin`: `true`
    - `padding`: `true`
    - `blockGap`: `{"sides":["horizontal","vertical"],"__experimentalDefault":"var( --wp--style--gallery-gap-default, var( --gallery-block--gutter-size, var( --wp--style--block-gap, 0.5em ) ) )"}`
 * [`color`](../../block-api/block-supports.md#color):
    - [`text`](../../block-api/block-supports.md#color-text):
      `false`
    - [`background`](../../block-api/block-supports.md#color-background):
      `true`
    - [`gradients`](../../block-api/block-supports.md#color-gradients):
      `true`
 * [`shadow`](../../block-api/block-supports.md#shadow):
   `true`
 * [`dimensions`](../../block-api/block-supports.md#dimensions):
    - `minHeight`: `true`
    - `minWidth`: `true`
 * [`layout`](../../block-api/block-supports.md#layout):
    - [`allowSwitching`](../../block-api/block-supports.md#layout-allowswitching):
      `false`
    - [`allowInheriting`](../../block-api/block-supports.md#layout-allowinheriting):
      `false`
    - [`allowEditing`](../../block-api/block-supports.md#layout-allowediting):
      `true`
    - [`allowOrientation`](../../block-api/block-supports.md#layout-alloworientation):
      `false`
    - [`allowJustification`](../../block-api/block-supports.md#layout-allowjustification):
      `false`
    - [`allowVerticalAlignment`](../../block-api/block-supports.md#layout-allowverticalalignment):
      `false`
    - [`allowWrap`](../../block-api/block-supports.md#layout-allowwrap):
      `false`
    - [`allowSizingOnChildren`](../../block-api/block-supports.md#layout-allowsizingonchildren):
      `true`
    - [`default`](../../block-api/block-supports.md#layout-default):
      `{"type":"flex"}`
 * [`filter`](../../block-api/block-supports.md#filter):
    - [`duotone`](../../block-api/block-supports.md#filter-duotone):
      `true`
 * [`interactivity`](../../block-api/block-supports.md#interactivity):
    - `clientNavigation`: `true`
 * [`listView`](../../block-api/block-supports.md#listview):
   `true`

## Context
_Defined via the [`usesContext` and `providesContext`](../../block-api/block-context.md)
properties in block.json._

**Uses context:**

 * `galleryId`
 * `postId`
 * `postType`

**Provides context:**

 * `allowResize`  attribute `allowResize`
 * `imageCrop`  attribute `imageCrop`
 * `fixedHeight`  attribute `fixedHeight`
 * `navigationButtonType`  attribute `navigationButtonType`

## CSS Selectors
_Defined via the [`selectors`](../../block-api/block-selectors.md)
property in block.json._

 * **filter**:
    - duotone: `.wp-block-gallery :where(img)`

## Block Markup
This is a [**hybrid block**](../../../getting-started/fundamentals/static-dynamic-rendering.md).
It saves static markup that the server may enhance during rendering.

```html
<!-- wp:gallery {"linkTo":"none","className":"columns-2"} -->
<figure
    class="wp-block-gallery has-nested-images columns-default is-cropped columns-2"
>
    <!-- wp:image {"id":1421,"sizeSlug":"large","linkDestination":"none"} -->
    <figure class="wp-block-image size-large">
        <img
            src="https://sergioestevaofolio.files.wordpress.com/2016/09/cropped-img_9054-1.jpg?w=190"
            alt="Image gallery image"
            class="wp-image-1421"
        />
    </figure>
    <!-- /wp:image -->

    <!-- wp:image {"id":1440,"sizeSlug":"large","linkDestination":"none"} -->
    <figure class="wp-block-image size-large">
        <img
            src="https://sergioestevaofolio.files.wordpress.com/2017/09/cropped-l1001498-1.jpg?w=580"
            alt="Image gallery image"
            class="wp-image-1440"
        />
    </figure>
    <!-- /wp:image -->
</figure>
<!-- /wp:gallery -->
```

## Source
 * [block.json](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/gallery/block.json)
   ([reference](../../block-api/block-metadata.md))
 * [Source directory](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/gallery/)
   — browse the `edit` and `save` source files, `index.php`, and more.
