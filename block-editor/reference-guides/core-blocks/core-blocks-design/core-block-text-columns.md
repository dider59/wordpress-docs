---
title: "Text Columns (deprecated)"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-design/core-block-text-columns/"
order: 103
depth: 3
last_modified: "December 21, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/packages/block-library/src/text-columns/README.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-design/core-block-tabs/"
next: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-embed/"
---
# Text Columns (deprecated)

This block is **deprecated** and should not be used in new content. Please use the
Columns block instead.

 * **Name:** `core/text-columns`
 * **Category:** [design](index.md)
 * **API Version:** [3](../../block-api/block-api-versions/index.md)
 * **Block Type:** [Static](../../../getting-started/fundamentals/static-dynamic-rendering.md)
   (saved in post content)

## Attributes
_Defined via the [`attributes`](../../block-api/block-attributes.md)
property in block.json._

| Attribute | [Type](../../block-api/block-attributes.md#type-validation) | [Default](../../block-api/block-attributes.md#default-value) | Description |
| ---       | --- | --- | --- |
| `content` | `array` | `[{},{}]` | [Source](../../block-api/block-attributes.md#value-source): `query`. [Selector](../../block-api/block-attributes.md#value-source): `p` |
| `columns` | `number` | `2` | — |
| `width`   | `string` | — | — |

## Supports
_Defined via the [`supports`](../../block-api/block-supports.md)
property in block.json._

 * [`inserter`](../../block-api/block-supports.md#inserter):
   `false`
 * [`interactivity`](../../block-api/block-supports.md#interactivity):
    - `clientNavigation`: `true`

## Block Markup
This is a [**static block**](../../../getting-started/fundamentals/static-dynamic-rendering.md).
The markup is saved directly in the post content.

```html
<!-- wp:core/text-columns {"width":"center"} -->
<div class="wp-block-text-columns aligncenter columns-2">
    <div class="wp-block-column">
        <p>One</p>
    </div>
    <div class="wp-block-column">
        <p>Two</p>
    </div>
</div>
<!-- /wp:core/text-columns -->
```

## Source
 * [block.json](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/text-columns/block.json)
   ([reference](../../block-api/block-metadata.md))
 * [Source directory](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/text-columns/)
   — browse the `edit` and `save` source files, `index.php`, and more.
