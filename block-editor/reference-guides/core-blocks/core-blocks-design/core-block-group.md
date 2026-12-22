---
title: "Group"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-design/core-block-group/"
order: 88
depth: 3
last_modified: "December 21, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/packages/block-library/src/group/README.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-design/core-block-comment-template/"
next: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-design/core-block-home-link/"
---
# Group

 Gather blocks in a layout container.

 * **Name:** `core/group`
 * **Category:** [design](index.md)
 * **API Version:** [3](../../block-api/block-api-versions/index.md)
 * **Block Type:** [Static](../../../getting-started/fundamentals/static-dynamic-rendering.md)
   (saved in post content)
 * **Keywords:** `container`, `wrapper`, `row`, `section`

## Attributes
_Defined via the [`attributes`](../../block-api/block-attributes.md)
property in block.json._

| Attribute      | [Type](../../block-api/block-attributes.md#type-validation) | [Default](../../block-api/block-attributes.md#default-value) | Description |
| ---            | --- | --- | --- |
| `tagName`      | `string` | `"div"` | — |
| `templateLock` | `string \| boolean` | — | [Enum](../../block-api/block-attributes.md#enum-validation): `all`, `insert`, `contentOnly`, `false` |

## Supports
_Defined via the [`supports`](../../block-api/block-supports.md)
property in block.json._

 * [`align`](../../block-api/block-supports.md#align):
   `"wide"`, `"full"`
 * [`anchor`](../../block-api/block-supports.md#anchor):
   `true`
 * [`ariaLabel`](../../block-api/block-supports.md#arialabel):
   `true`
 * [`html`](../../block-api/block-supports.md#html):
   `false`
 * [`background`](../../block-api/block-supports.md#background):
    - `backgroundImage`: `true`
    - `backgroundSize`: `true`
    - `gradient`: `true`
 * [`color`](../../block-api/block-supports.md#color):
    - [`gradients`](../../block-api/block-supports.md#color-gradients):
      `true`
    - [`heading`](../../block-api/block-supports.md#color-heading):
      `true`
    - [`button`](../../block-api/block-supports.md#color-button):
      `true`
    - [`link`](../../block-api/block-supports.md#color-link):
      `true`
 * [`shadow`](../../block-api/block-supports.md#shadow):
   `true`
 * [`transform`](../../block-api/block-supports.md#transform):
    - `rotate`: `true`
    - `translate`: `true`
    - `scale`: `true`
 * [`spacing`](../../block-api/block-supports.md#spacing):
    - `margin`: `["top","bottom"]`
    - `padding`: `true`
    - `blockGap`: `["horizontal","vertical"]`
 * [`dimensions`](../../block-api/block-supports.md#dimensions):
    - `minHeight`: `true`
    - `minWidth`: `true`
 * [`position`](../../block-api/block-supports.md#position):
    - `sticky`: `true`
 * [`typography`](../../block-api/block-supports.md#typography):
    - [`fontSize`](../../block-api/block-supports.md#typography-fontsize):
      `true`
    - [`lineHeight`](../../block-api/block-supports.md#typography-lineheight):
      `true`
    - `textColumns`: `true`
 * [`layout`](../../block-api/block-supports.md#layout):
    - [`allowSizingOnChildren`](../../block-api/block-supports.md#layout-allowsizingonchildren):
      `true`
 * [`interactivity`](../../block-api/block-supports.md#interactivity):
    - `clientNavigation`: `true`
 * [`allowedBlocks`](../../block-api/block-supports.md#allowedblocks):
   `true`

## Block Markup
This is a [**static block**](../../../getting-started/fundamentals/static-dynamic-rendering.md).
The markup is saved directly in the post content.

```html
<!-- wp:group {"align":"full","backgroundColor":"secondary","layout":{"type":"default"}} -->
<div class="wp-block-group alignfull has-secondary-background-color has-background">
    <!-- wp:paragraph -->
    <p>This is a group block.</p>
    <!-- /wp:paragraph -->

    <!-- wp:paragraph -->
    <p>Group block content.</p>
    <!-- /wp:paragraph -->
    </div>
    <!-- /wp:group -->
```

## Source
 * [block.json](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/group/block.json)
   ([reference](../../block-api/block-metadata.md))
 * [Source directory](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/group/)
   — browse the `edit` and `save` source files, `index.php`, and more.
