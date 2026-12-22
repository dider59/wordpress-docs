---
title: "Cover"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-media/core-block-cover/"
order: 108
depth: 3
last_modified: "December 3, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/packages/block-library/src/cover/README.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-media/core-block-audio/"
next: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-media/core-block-file/"
---
# Cover

## Restricting video embed providers
The Cover block can use a background video embedded from a URL. The `allowedVideoProviders`
attribute controls which providers are offered when embedding a video. It accepts
an array of provider slugs and defaults to all supported providers: `youtube`, `vimeo`,
`videopress`, `animoto`, `tiktok`, and `wordpress-tv`.

This attribute can only _remove_ providers from the supported list, never add new
ones. If no providers remain allowed, the “Embed video from URL” option is hidden
entirely.

You can apply this attribute directly in the block markup. For example, the following
markup allows only YouTube and Vimeo.

```html
<!-- wp:cover {"allowedVideoProviders":["youtube","vimeo"]} -->
<div class="wp-block-cover">
    <span aria-hidden="true" class="wp-block-cover__background has-background-dim-100 has-background-dim"></span>
    <div class="wp-block-cover__inner-container"></div>
</div>
<!-- /wp:cover -->
```

You can also use [block filters](../../filters/block-filters.md)
to set the default value globally. The example below removes YouTube from every
Cover block while keeping the other providers.

```php
function example_restrict_cover_video_providers( $args, $block_type ) {

    if ( 'core/cover' !== $block_type ) {
        return $args;
    }

    if ( ! isset( $args['attributes']['allowedVideoProviders']['default'] ) ) {
        return $args;
    }

    // Remove YouTube.
    $args['attributes']['allowedVideoProviders']['default'] = array_values(
        array_diff(
            $args['attributes']['allowedVideoProviders']['default'],
            [ 'youtube' ]
        )
    );

    return $args;
}
add_filter( 'register_block_type_args', 'example_restrict_cover_video_providers', 10, 2 );
```

To disable video embeds entirely, either `unset` the attribute’s default or set
it to an empty array. The example below removes it for every Cover block.

```php
function example_disable_cover_video_embeds( $args, $block_type ) {

    if ( 'core/cover' !== $block_type ) {
        return $args;
    }

    unset( $args['attributes']['allowedVideoProviders']['default'] );

    return $args;
}
add_filter( 'register_block_type_args', 'example_disable_cover_video_embeds', 10, 2 );
```

## Overlay color and opacity
The Cover block’s overlay controls are part of its color settings. The opacity slider
sets how transparent the overlay color is, so it appears next to that color rather
than on its own.

Both controls only appear if the block has at least one color or gradient to pick
from. A `theme.json` that leaves the block with none, like the one below, hides
them:

```json
{
    "version": 3,
    "settings": {
        "color": {
            "defaultPalette": false,
            "defaultGradients": false,
            "palette": [],
            "gradients": []
        }
    }
}
```

Turning on `color.custom` or `color.customGradient` will not bring them back. Those
settings add the custom color picker, they do not give the block anything to pick
from. To show the overlay controls again, give the block a color or gradient, either
for every block or just the Cover block:

```json
{
    "version": 3,
    "settings": {
        "blocks": {
            "core/cover": {
                "color": {
                    "defaultGradients": true
                }
            }
        }
    }
}
```

 Add an image or video with a text overlay.

 * **Name:** `core/cover`
 * **Category:** [media](index.md)
 * **API Version:** [3](../../block-api/block-api-versions/index.md)
 * **Block Type:** [Hybrid](../../../getting-started/fundamentals/static-dynamic-rendering.md)
   (static save + server enhancements)

## Attributes
_Defined via the [`attributes`](../../block-api/block-attributes.md)
property in block.json._

| Attribute               | [Type](../../block-api/block-attributes.md#type-validation) | [Default](../../block-api/block-attributes.md#default-value) | Description |
| ---                     | --- | --- | --- |
| `url`                   | `string` | — | [Role](../../block-api/block-attributes.md#role): `content` |
| `useFeaturedImage`      | `boolean` | `false` | — |
| `id`                    | `number` | — | — |
| `alt`                   | `string` | `""` | — |
| `hasParallax`           | `boolean` | `false` | — |
| `isRepeated`            | `boolean` | `false` | — |
| `dimRatio`              | `number` | `100` | — |
| `overlayColor`          | `string` | — | — |
| `customOverlayColor`    | `string` | — | — |
| `isUserOverlayColor`    | `boolean` | — | — |
| `backgroundType`        | `string` | `"image"` | — |
| `focalPoint`            | `object` | — | — |
| `gradient`              | `string` | — | — |
| `customGradient`        | `string` | — | — |
| `contentPosition`       | `string` | — | — |
| `isDark`                | `boolean` | `true` | — |
| `templateLock`          | `string \| boolean` | — | [Enum](../../block-api/block-attributes.md#enum-validation): `all`, `insert`, `contentOnly`, `false` |
| `tagName`               | `string` | `"div"` | — |
| `sizeSlug`              | `string` | — | — |
| `poster`                | `string` | — | [Source](../../block-api/block-attributes.md#value-source): `attribute`. [Selector](../../block-api/block-attributes.md#value-source): `video`. [HTML attr](../../block-api/block-attributes.md#attribute-source): `poster` |
| `allowedVideoProviders` | `array` | `["youtube","vimeo","videopress","animoto","tiktok","wordpress-tv"]` | — |

## Supports
_Defined via the [`supports`](../../block-api/block-supports.md)
property in block.json._

 * [`anchor`](../../block-api/block-supports.md#anchor):
   `true`
 * [`align`](../../block-api/block-supports.md#align):
   `true`
 * [`html`](../../block-api/block-supports.md#html):
   `false`
 * [`shadow`](../../block-api/block-supports.md#shadow):
   `true`
 * [`spacing`](../../block-api/block-supports.md#spacing):
    - `padding`: `true`
    - `margin`: `["top","bottom"]`
    - `blockGap`: `true`
 * [`color`](../../block-api/block-supports.md#color):
    - [`heading`](../../block-api/block-supports.md#color-heading):
      `true`
    - [`text`](../../block-api/block-supports.md#color-text):
      `true`
    - [`link`](../../block-api/block-supports.md#color-link):
      `true`
    - [`button`](../../block-api/block-supports.md#color-button):
      `true`
    - [`background`](../../block-api/block-supports.md#color-background):
      `false`
    - [`enableContrastChecker`](../../block-api/block-supports.md#color-enablecontrastchecker):
      `false`
 * [`dimensions`](../../block-api/block-supports.md#dimensions):
    - `aspectRatio`: `true`
    - `minHeight`: `true`
    - `minWidth`: `true`
 * [`typography`](../../block-api/block-supports.md#typography):
    - [`fontSize`](../../block-api/block-supports.md#typography-fontsize):
      `true`
    - [`lineHeight`](../../block-api/block-supports.md#typography-lineheight):
      `true`
 * [`layout`](../../block-api/block-supports.md#layout):
    - [`allowJustification`](../../block-api/block-supports.md#layout-allowjustification):
      `false`
 * [`interactivity`](../../block-api/block-supports.md#interactivity):
    - `clientNavigation`: `true`
    - `interactive`: `true`
 * [`filter`](../../block-api/block-supports.md#filter):
    - [`duotone`](../../block-api/block-supports.md#filter-duotone):
      `true`
 * [`allowedBlocks`](../../block-api/block-supports.md#allowedblocks):
   `true`

## Context
_Defined via the [`usesContext` and `providesContext`](../../block-api/block-context.md)
properties in block.json._

**Uses context:**

 * `postId`
 * `postType`

## CSS Selectors
_Defined via the [`selectors`](../../block-api/block-selectors.md)
property in block.json._

 * **filter**:
    - duotone: `.wp-block-cover > .wp-block-cover__image-background, .wp-block-cover > picture > .wp-block-cover__image-background, .wp-block-cover > .wp-block-cover__video-background`

## Block Markup
This is a [**hybrid block**](../../../getting-started/fundamentals/static-dynamic-rendering.md).
It saves static markup that the server may enhance during rendering.

```html
<!-- wp:cover {"url":"data:image/jpeg;base64,/9j/2wBDAAMCAgICAgMCAgIDAwMDBAYEBAQEBAgGBgUGCQgKCgkICQkKDA8MCgsOCwkJDRENDg8QEBEQCgwSExIQEw8QEBD/yQALCAABAAEBAREA/8wABgAQEAX/2gAIAQEAAD8A0s8g/9k=","dimRatio":40} -->
<div class="wp-block-cover">
    <img class="wp-block-cover__image-background" alt="" src="data:image/jpeg;base64,/9j/2wBDAAMCAgICAgMCAgIDAwMDBAYEBAQEBAgGBgUGCQgKCgkICQkKDA8MCgsOCwkJDRENDg8QEBEQCgwSExIQEw8QEBD/yQALCAABAAEBAREA/8wABgAQEAX/2gAIAQEAAD8A0s8g/9k=" />
    <span aria-hidden="true" class="wp-block-cover__background has-background-dim-40 has-background-dim"></span>
    <div class="wp-block-cover__inner-container">
        <!-- wp:paragraph {"align":"center","placeholder":"Write title…","fontSize":"large"} -->
        <p class="has-text-align-center has-large-font-size">
            Guten Berg!
        </p>
        <!-- /wp:paragraph -->
    </div>
</div>
<!-- /wp:cover -->
```

## Source
 * [block.json](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/cover/block.json)
   ([reference](../../block-api/block-metadata.md))
 * [Source directory](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/cover/)
   — browse the `edit` and `save` source files, `index.php`, and more.
