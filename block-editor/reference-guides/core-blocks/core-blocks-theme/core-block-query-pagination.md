---
title: "Pagination"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-theme/core-block-query-pagination/"
order: 176
depth: 3
last_modified: "December 21, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/packages/block-library/src/query-pagination/README.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-theme/core-block-query-pagination-previous/"
next: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-theme/core-block-query-title/"
---
# Pagination

 Display a paginated navigation to next/previous set of posts, when applicable.

 * **Name:** `core/query-pagination`
 * **Category:** [theme](index.md)
 * **API Version:** [3](../../block-api/block-api-versions/index.md)
 * **Block Type:** [Hybrid](../../../getting-started/fundamentals/static-dynamic-rendering.md)
   (static save + server enhancements)

## Block Relationships
**[Ancestor](../../block-api/block-metadata.md#ancestor)
blocks:**
 – [`core/query`](core-block-query.md)

**[Allowed](../../block-api/block-metadata.md#allowed-blocks)
inner blocks:**
 – [`core/query-pagination-previous`](core-block-query-pagination-previous.md)
 – [`core/query-pagination-numbers`](core-block-query-pagination-numbers.md)
 – [`core/query-pagination-next`](core-block-query-pagination-next.md)

## Attributes
_Defined via the [`attributes`](../../block-api/block-attributes.md)
property in block.json._

| Attribute         | [Type](../../block-api/block-attributes.md#type-validation) | [Default](../../block-api/block-attributes.md#default-value) | Description |
| ---               | --- | --- | --- |
| `paginationArrow` | `string` | `"none"` | — |
| `showLabel`       | `boolean` | `true` | — |

## Supports
_Defined via the [`supports`](../../block-api/block-supports.md)
property in block.json._

 * [`anchor`](../../block-api/block-supports.md#anchor):
   `true`
 * [`align`](../../block-api/block-supports.md#align):
   `true`
 * [`reusable`](../../block-api/block-supports.md#reusable):
   `false`
 * [`html`](../../block-api/block-supports.md#html):
   `false`
 * [`background`](../../block-api/block-supports.md#background):
    - `gradient`: `true`
 * [`color`](../../block-api/block-supports.md#color):
    - [`gradients`](../../block-api/block-supports.md#color-gradients):
      `true`
    - [`link`](../../block-api/block-supports.md#color-link):
      `true`
 * [`spacing`](../../block-api/block-supports.md#spacing):
    - `padding`: `true`
    - `margin`: `true`
    - `blockGap`: `true`
 * [`layout`](../../block-api/block-supports.md#layout):
    - [`allowSwitching`](../../block-api/block-supports.md#layout-allowswitching):
      `false`
    - [`allowInheriting`](../../block-api/block-supports.md#layout-allowinheriting):
      `false`
    - [`default`](../../block-api/block-supports.md#layout-default):
      `{"type":"flex"}`
 * [`typography`](../../block-api/block-supports.md#typography):
    - [`fontSize`](../../block-api/block-supports.md#typography-fontsize):
      `true`
    - [`lineHeight`](../../block-api/block-supports.md#typography-lineheight):
      `true`
 * [`interactivity`](../../block-api/block-supports.md#interactivity):
    - `clientNavigation`: `true`

## Context
_Defined via the [`usesContext` and `providesContext`](../../block-api/block-context.md)
properties in block.json._

**Uses context:**

 * `queryId`
 * `query`

**Provides context:**

 * `paginationArrow`  attribute `paginationArrow`
 * `showLabel`  attribute `showLabel`

## Block Markup
This is a [**hybrid block**](../../../getting-started/fundamentals/static-dynamic-rendering.md).
It saves static markup that the server may enhance during rendering.

```html
<!-- wp:query-pagination -->
<!-- /wp:query-pagination -->
```

## Source
 * [block.json](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/query-pagination/block.json)
   ([reference](../../block-api/block-metadata.md))
 * [Source directory](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/query-pagination/)
   — browse the `edit` and `save` source files, `index.php`, and more.
