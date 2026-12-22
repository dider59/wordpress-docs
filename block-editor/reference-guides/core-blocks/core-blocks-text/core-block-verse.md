---
title: "Poetry"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-text/core-block-verse/"
order: 137
depth: 3
last_modified: "December 21, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/packages/block-library/src/verse/README.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-text/core-block-table/"
next: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-theme/"
---
# Poetry

 Insert poetry. Use special spacing formats. Or quote song lyrics.

 * **Name:** `core/verse`
 * **Category:** [text](index.md)
 * **API Version:** [3](../../block-api/block-api-versions/index.md)
 * **Block Type:** [Static](../../../getting-started/fundamentals/static-dynamic-rendering.md)
   (saved in post content)
 * **Keywords:** `poetry`, `poem`, `verse`, `stanza`, `song`, `lyrics`

## Attributes
_Defined via the [`attributes`](../../block-api/block-attributes.md)
property in block.json._

| Attribute | [Type](../../block-api/block-attributes.md#type-validation) | [Default](../../block-api/block-attributes.md#default-value) | Description |
| ---       | --- | --- | --- |
| `content` | `rich-text` | — | [Source](../../block-api/block-attributes.md#value-source): `rich-text`. [Selector](../../block-api/block-attributes.md#value-source): `pre`. [Role](../../block-api/block-attributes.md#role): `content` |

## Supports
_Defined via the [`supports`](../../block-api/block-supports.md)
property in block.json._

 * [`anchor`](../../block-api/block-supports.md#anchor):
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
 * [`typography`](../../block-api/block-supports.md#typography):
    - [`fontSize`](../../block-api/block-supports.md#typography-fontsize):
      `true`
    - [`lineHeight`](../../block-api/block-supports.md#typography-lineheight):
      `true`
    - [`textAlign`](../../block-api/block-supports.md#typography-textalign):
      `true`
    - `textColumns`: `true`
    - `textIndent`: `true`
    - `fitText`: `true`
 * [`shadow`](../../block-api/block-supports.md#shadow):
   `true`
 * [`spacing`](../../block-api/block-supports.md#spacing):
    - `margin`: `true`
    - `padding`: `true`
 * [`interactivity`](../../block-api/block-supports.md#interactivity):
    - `clientNavigation`: `true`

## Block Markup
This is a [**static block**](../../../getting-started/fundamentals/static-dynamic-rendering.md).
The markup is saved directly in the post content.

```html
<!-- wp:core/verse -->
<pre class="wp-block-verse">A <em>verse</em>…<br>And more!</pre>
<!-- /wp:core/verse -->
```

## Source
 * [block.json](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/verse/block.json)
   ([reference](../../block-api/block-metadata.md))
 * [Source directory](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/verse/)
   — browse the `edit` and `save` source files, `index.php`, and more.
