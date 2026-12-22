---
title: "Audio"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-media/core-block-audio/"
order: 107
depth: 3
last_modified: "October 14, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/packages/block-library/src/audio/README.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-media/"
next: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-media/core-block-cover/"
---
# Audio

 Embed a simple audio player.

 * **Name:** `core/audio`
 * **Category:** [media](index.md)
 * **API Version:** [3](../../block-api/block-api-versions/index.md)
 * **Block Type:** [Static](../../../getting-started/fundamentals/static-dynamic-rendering.md)
   (saved in post content)
 * **Keywords:** `music`, `sound`, `podcast`, `recording`

## Attributes
_Defined via the [`attributes`](../../block-api/block-attributes.md)
property in block.json._

| Attribute  | [Type](../../block-api/block-attributes.md#type-validation) | [Default](../../block-api/block-attributes.md#default-value) | Description |
| ---        | --- | --- | --- |
| `blob`     | `string` | — | [Role](../../block-api/block-attributes.md#role): `local` |
| `src`      | `string` | — | [Source](../../block-api/block-attributes.md#value-source): `attribute`. [Selector](../../block-api/block-attributes.md#value-source): `audio`. [HTML attr](../../block-api/block-attributes.md#attribute-source): `src`. [Role](../../block-api/block-attributes.md#role): `content` |
| `caption`  | `rich-text` | — | [Source](../../block-api/block-attributes.md#value-source): `rich-text`. [Selector](../../block-api/block-attributes.md#value-source): `figcaption`. [Role](../../block-api/block-attributes.md#role): `content` |
| `id`       | `number` | — | [Role](../../block-api/block-attributes.md#role): `content` |
| `autoplay` | `boolean` | — | [Source](../../block-api/block-attributes.md#value-source): `attribute`. [Selector](../../block-api/block-attributes.md#value-source): `audio`. [HTML attr](../../block-api/block-attributes.md#attribute-source): `autoplay` |
| `loop`     | `boolean` | — | [Source](../../block-api/block-attributes.md#value-source): `attribute`. [Selector](../../block-api/block-attributes.md#value-source): `audio`. [HTML attr](../../block-api/block-attributes.md#attribute-source): `loop` |
| `preload`  | `string` | — | [Source](../../block-api/block-attributes.md#value-source): `attribute`. [Selector](../../block-api/block-attributes.md#value-source): `audio`. [HTML attr](../../block-api/block-attributes.md#attribute-source): `preload` |

## Supports
_Defined via the [`supports`](../../block-api/block-supports.md)
property in block.json._

 * [`anchor`](../../block-api/block-supports.md#anchor):
   `true`
 * [`align`](../../block-api/block-supports.md#align):
   `true`
 * [`color`](../../block-api/block-supports.md#color):
    - [`background`](../../block-api/block-supports.md#color-background):
      `false`
    - [`link`](../../block-api/block-supports.md#color-link):
      `true`
    - [`text`](../../block-api/block-supports.md#color-text):
      `false`
 * [`spacing`](../../block-api/block-supports.md#spacing):
    - `margin`: `true`
    - `padding`: `true`
 * [`interactivity`](../../block-api/block-supports.md#interactivity):
    - `clientNavigation`: `true`

## Block Markup
This is a [**static block**](../../../getting-started/fundamentals/static-dynamic-rendering.md).
The markup is saved directly in the post content.

```html
<!-- wp:core/audio {"align":"right"} -->
<figure class="wp-block-audio alignright">
    <audio controls="" src="data:audio/mpeg;base64,/+MYxAAAAANIAAAAAExBTUUzLjk4LjIAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"></audio>
</figure>
<!-- /wp:core/audio -->
```

## Source
 * [block.json](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/audio/block.json)
   ([reference](../../block-api/block-metadata.md))
 * [Source directory](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/audio/)
   — browse the `edit` and `save` source files, `index.php`, and more.
