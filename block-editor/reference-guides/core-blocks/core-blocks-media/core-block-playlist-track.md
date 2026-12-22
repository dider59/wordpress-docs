---
title: "Playlist track"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-media/core-block-playlist-track/"
order: 114
depth: 3
last_modified: "December 21, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/packages/block-library/src/playlist-track/README.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-media/core-block-media-text/"
next: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-media/core-block-playlist/"
---
# Playlist track

 Playlist track.

 * **Name:** `core/playlist-track`
 * **Category:** [media](index.md)
 * **API Version:** [3](../../block-api/block-api-versions/index.md)
 * **Block Type:** [Dynamic](../../../getting-started/fundamentals/static-dynamic-rendering.md)
   (server-rendered)
 * **Keywords:** `music`, `sound`

## Block Relationships
**[Parent](../../block-api/block-metadata.md#parent)
blocks (direct):**
 – [`core/playlist`](core-block-playlist.md)

## Attributes
_Defined via the [`attributes`](../../block-api/block-attributes.md)
property in block.json._

| Attribute  | [Type](../../block-api/block-attributes.md#type-validation) | [Default](../../block-api/block-attributes.md#default-value) | Description |
| ---        | --- | --- | --- |
| `blob`     | `string` | — | [Role](../../block-api/block-attributes.md#role): `local` |
| `id`       | `number` | — | [Role](../../block-api/block-attributes.md#role): `content` |
| `src`      | `string` | — | [Role](../../block-api/block-attributes.md#role): `content` |
| `type`     | `string` | `"audio"` | — |
| `album`    | `string` | — | [Role](../../block-api/block-attributes.md#role): `content` |
| `artist`   | `string` | — | [Role](../../block-api/block-attributes.md#role): `content` |
| `image`    | `string` | — | [Role](../../block-api/block-attributes.md#role): `content` |
| `imageAlt` | `string` | — | [Role](../../block-api/block-attributes.md#role): `content` |
| `length`   | `string` | — | [Role](../../block-api/block-attributes.md#role): `content` |
| `title`    | `string` | — | [Role](../../block-api/block-attributes.md#role): `content` |

## Supports
_Defined via the [`supports`](../../block-api/block-supports.md)
property in block.json._

 * [`html`](../../block-api/block-supports.md#html):
   `false`
 * [`interactivity`](../../block-api/block-supports.md#interactivity):
    - `clientNavigation`: `true`
 * [`reusable`](../../block-api/block-supports.md#reusable):
   `false`
 * [`visibility`](../../block-api/block-supports.md#visibility):
   `false`

## Context
_Defined via the [`usesContext` and `providesContext`](../../block-api/block-context.md)
properties in block.json._

**Uses context:**

 * `showArtists`
 * `showImages`

## Block Markup
This is a [**dynamic block**](../../../getting-started/fundamentals/static-dynamic-rendering.md).
It is rendered on the server and does not save HTML in post content.

In post content, it is stored as a block comment:

```html
<!-- wp:core/playlist-track {"id":123,"src":"https://example.com/audio.mp3","album":"Example album","artist":"Example creator","image":"https://example.com/track-image.jpg","imageAlt":"Track image","length":"3:21","title":"Sample track"} /-->
```

## Source
 * [block.json](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/playlist-track/block.json)
   ([reference](../../block-api/block-metadata.md))
 * [Source directory](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/playlist-track/)
   — browse the `edit` and `save` source files, `index.php`, and more.
