---
title: "Tab"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-design/core-block-tab/"
order: 100
depth: 3
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/packages/block-library/src/tab/README.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-design/core-block-tab-panels/"
next: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-design/core-block-table-of-contents/"
---
# Tab

This block is **experimental** and may change or be removed without notice.

A single tab button in the tab list.

 * **Name:** `core/tab`
 * **Category:** [design](index.md)
 * **API Version:** [3](../../block-api/block-api-versions/index.md)
 * **Block Type:** [Hybrid](../../../getting-started/fundamentals/static-dynamic-rendering.md)
   (static save + server enhancements)

## Block Relationships
**[Parent](../../block-api/block-metadata.md#parent)
blocks (direct):**
 – [`core/tab-list`](core-block-tab-list.md)

## Attributes
_Defined via the [`attributes`](../../block-api/block-attributes.md)
property in block.json._

_This block has no custom attributes._

## Supports
_Defined via the [`supports`](../../block-api/block-supports.md)
property in block.json._

 * [`html`](../../block-api/block-supports.md#html):
   `false`
 * [`reusable`](../../block-api/block-supports.md#reusable):
   `false`
 * [`visibility`](../../block-api/block-supports.md#visibility):
   `false`
 * [`lock`](../../block-api/block-supports.md#lock):
   `false`
 * [`color`](../../block-api/block-supports.md#color):
    - [`background`](../../block-api/block-supports.md#color-background):
      `true`
    - [`text`](../../block-api/block-supports.md#color-text):
      `true`
 * [`typography`](../../block-api/block-supports.md#typography):
    - [`fontSize`](../../block-api/block-supports.md#typography-fontsize):
      `true`
    - [`textAlign`](../../block-api/block-supports.md#typography-textalign):
      `true`
 * [`spacing`](../../block-api/block-supports.md#spacing):
    - `padding`: `true`

## Context
_Defined via the [`usesContext` and `providesContext`](../../block-api/block-context.md)
properties in block.json._

**Uses context:**

 * `core/tabs-list`
 * `core/tabs-activeTabIndex`
 * `core/tabs-editorActiveTabIndex`
 * `core/tab-index`
 * `core/tab-id`
 * `core/tab-label`

## Block Markup
This is a [**hybrid block**](../../../getting-started/fundamentals/static-dynamic-rendering.md).
It saves static markup that the server may enhance during rendering.

```html
<!-- wp:tab -->
<!-- Content... -->
<!-- /wp:tab -->
```

## Source
 * [block.json](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/tab/block.json)
   ([reference](../../block-api/block-metadata.md))
 * [Source directory](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/tab/)
   — browse `edit.js`, `save.js`, `index.php`, and more.
