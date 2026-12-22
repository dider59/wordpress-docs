---
title: "Pattern"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-reusable/core-block-block/"
order: 118
depth: 3
last_modified: "October 14, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/packages/block-library/src/block/README.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-reusable/"
next: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-text/"
---
# Pattern

 Reuse this design across your site.

 * **Name:** `core/block`
 * **Category:** [reusable](index.md)
 * **API Version:** [3](../../block-api/block-api-versions/index.md)
 * **Block Type:** [Dynamic](../../../getting-started/fundamentals/static-dynamic-rendering.md)
   (server-rendered)
 * **Keywords:** `reusable`

## Attributes
_Defined via the [`attributes`](../../block-api/block-attributes.md)
property in block.json._

| Attribute | [Type](../../block-api/block-attributes.md#type-validation) | [Default](../../block-api/block-attributes.md#default-value) | Description |
| ---       | --- | --- | --- |
| `ref`     | `number` | — | — |
| `content` | `object` | `{}` | — |

## Supports
_Defined via the [`supports`](../../block-api/block-supports.md)
property in block.json._

 * [`customClassName`](../../block-api/block-supports.md#customclassname):
   `false`
 * [`html`](../../block-api/block-supports.md#html):
   `false`
 * [`inserter`](../../block-api/block-supports.md#inserter):
   `false`
 * [`renaming`](../../block-api/block-supports.md#renaming):
   `false`
 * [`interactivity`](../../block-api/block-supports.md#interactivity):
    - `clientNavigation`: `true`
 * `customCSS`: `false`
 * [`visibility`](../../block-api/block-supports.md#visibility):
   `false`

## Context
_Defined via the [`usesContext` and `providesContext`](../../block-api/block-context.md)
properties in block.json._

**Provides context:**

 * `pattern/overrides`  attribute `content`

## Block Markup
This is a [**dynamic block**](../../../getting-started/fundamentals/static-dynamic-rendering.md).
It is rendered on the server and does not save HTML in post content.

In post content, it is stored as a block comment:

```html
<!-- wp:core/block {"ref":123} /-->
```

## Source
 * [block.json](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/block/block.json)
   ([reference](../../block-api/block-metadata.md))
 * [Source directory](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/block/)
   — browse the `edit` and `save` source files, `index.php`, and more.
