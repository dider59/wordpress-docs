---
title: "Terms Query"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-theme/core-block-terms-query/"
order: 189
depth: 3
last_modified: "December 21, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/packages/block-library/src/terms-query/README.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-theme/core-block-term-template/"
next: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-widgets/"
---
# Terms Query

 An advanced block that allows displaying taxonomy terms based on different query
parameters and visual configurations.

 * **Name:** `core/terms-query`
 * **Category:** [theme](index.md)
 * **API Version:** [3](../../block-api/block-api-versions/index.md)
 * **Block Type:** [Static](../../../getting-started/fundamentals/static-dynamic-rendering.md)
   (saved in post content)
 * **Keywords:** `terms`, `taxonomy`, `categories`, `tags`, `list`

## Attributes
_Defined via the [`attributes`](../../block-api/block-attributes.md)
property in block.json._

| Attribute   | [Type](../../block-api/block-attributes.md#type-validation) | [Default](../../block-api/block-attributes.md#default-value)                     | Description |
| ---         | --- | --- | --- |
| `termQuery` | `object` | `{"perPage":10,"taxonomy":"category","order":"asc","orderBy":"name","include":[],"hideEmpty":true,"showNested":false,"inherit":false}` | — |
| `tagName`   | `string` | `"div"` | — |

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
    - `padding`: `true`
    - `margin`: `true`
    - `blockGap`: `true`
 * [`interactivity`](../../block-api/block-supports.md#interactivity):
   `true`

## Context
_Defined via the [`usesContext` and `providesContext`](../../block-api/block-context.md)
properties in block.json._

**Uses context:**

 * `templateSlug`

**Provides context:**

 * `termQuery`  attribute `termQuery`

## Block Markup
This is a [**static block**](../../../getting-started/fundamentals/static-dynamic-rendering.md).
The markup is saved directly in the post content.

```html
<!-- wp:terms-query -->
<div class="wp-block-terms-query"></div>
<!-- /wp:terms-query -->
```

## Source
 * [block.json](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/terms-query/block.json)
   ([reference](../../block-api/block-metadata.md))
 * [Source directory](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/terms-query/)
   — browse the `edit` and `save` source files, `index.php`, and more.
