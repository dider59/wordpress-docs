---
title: "Comment Content"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-theme/core-block-comment-content/"
order: 143
depth: 3
last_modified: "December 17, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/packages/block-library/src/comment-content/README.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-theme/core-block-comment-author-name/"
next: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-theme/core-block-comment-date/"
---
# Comment Content

 Display the contents of a comment.

 * **Name:** `core/comment-content`
 * **Category:** [theme](index.md)
 * **API Version:** [3](../../block-api/block-api-versions/index.md)
 * **Block Type:** [Dynamic](../../../getting-started/fundamentals/static-dynamic-rendering.md)
   (server-rendered)

## Block Relationships
**[Ancestor](../../block-api/block-metadata.md#ancestor)
blocks:**
 – [`core/comment-template`](../core-blocks-design/core-block-comment-template.md)

## Attributes
_Defined via the [`attributes`](../../block-api/block-attributes.md)
property in block.json._

_This block has no custom attributes._

## Supports
_Defined via the [`supports`](../../block-api/block-supports.md)
property in block.json._

 * [`anchor`](../../block-api/block-supports.md#anchor):
   `true`
 * [`background`](../../block-api/block-supports.md#background):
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
 * [`typography`](../../block-api/block-supports.md#typography):
    - [`fontSize`](../../block-api/block-supports.md#typography-fontsize):
      `true`
    - [`lineHeight`](../../block-api/block-supports.md#typography-lineheight):
      `true`
    - [`textAlign`](../../block-api/block-supports.md#typography-textalign):
      `true`
 * [`spacing`](../../block-api/block-supports.md#spacing):
    - `padding`: `["horizontal","vertical"]`
 * [`html`](../../block-api/block-supports.md#html):
   `false`

## Context
_Defined via the [`usesContext` and `providesContext`](../../block-api/block-context.md)
properties in block.json._

**Uses context:**

 * `commentId`

## Block Markup
This is a [**dynamic block**](../../../getting-started/fundamentals/static-dynamic-rendering.md).
It is rendered on the server and does not save HTML in post content.

In post content, it is stored as a block comment:

```html
<!-- wp:comment-content /-->
```

## Source
 * [block.json](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/comment-content/block.json)
   ([reference](../../block-api/block-metadata.md))
 * [Source directory](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/comment-content/)
   — browse the `edit` and `save` source files, `index.php`, and more.
