---
title: "Query Loop"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-theme/core-block-query/"
order: 179
depth: 3
last_modified: "December 21, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/packages/block-library/src/query/README.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-theme/core-block-query-total/"
next: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-theme/core-block-read-more/"
---
# Query Loop

 An advanced block that allows displaying post types based on different query parameters
and visual configurations.

 * **Name:** `core/query`
 * **Category:** [theme](index.md)
 * **API Version:** [3](../../block-api/block-api-versions/index.md)
 * **Block Type:** [Hybrid](../../../getting-started/fundamentals/static-dynamic-rendering.md)
   (static save + server enhancements)
 * **Keywords:** `posts`, `list`, `blog`, `blogs`, `custom post types`

## Attributes
_Defined via the [`attributes`](../../block-api/block-attributes.md)
property in block.json._

| Attribute            | [Type](../../block-api/block-attributes.md#type-validation) | [Default](../../block-api/block-attributes.md#default-value) | Description |
| ---                  | --- | --- | --- |
| `queryId`            | `number` | — | — |
| `query`              | `object` | `{"perPage":null,"pages":0,"offset":0,"postType":"post","order":"desc","orderBy":"date","author":"","search":"","exclude":[],"sticky":"","inherit":true,"taxQuery":null,"parents":[],"format":[],"excludeCurrent":null}` | — |
| `tagName`            | `string` | `"div"` | — |
| `namespace`          | `string` | — | — |
| `enhancedPagination` | `boolean` | `false` | — |

## Supports
_Defined via the [`supports`](../../block-api/block-supports.md)
property in block.json._

 * [`anchor`](../../block-api/block-supports.md#anchor):
   `true`
 * [`align`](../../block-api/block-supports.md#align):
   `"wide"`, `"full"`
 * [`html`](../../block-api/block-supports.md#html):
   `false`
 * [`layout`](../../block-api/block-supports.md#layout):
   `true`
 * [`spacing`](../../block-api/block-supports.md#spacing):
    - `blockGap`: `true`
 * [`interactivity`](../../block-api/block-supports.md#interactivity):
   `true`

## Context
_Defined via the [`usesContext` and `providesContext`](../../block-api/block-context.md)
properties in block.json._

**Uses context:**

 * `templateSlug`
 * `postType`

**Provides context:**

 * `queryId`  attribute `queryId`
 * `query`  attribute `query`
 * `displayLayout`  attribute `displayLayout`
 * `enhancedPagination`  attribute `enhancedPagination`

## Block Markup
This is a [**hybrid block**](../../../getting-started/fundamentals/static-dynamic-rendering.md).
It saves static markup that the server may enhance during rendering.

```html
<!-- wp:query -->
<div class="wp-block-query"></div>
<!-- /wp:query -->
```

## Source
 * [block.json](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/query/block.json)
   ([reference](../../block-api/block-metadata.md))
 * [Source directory](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/query/)
   — browse the `edit` and `save` source files, `index.php`, and more.
