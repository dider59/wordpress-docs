---
title: "Custom HTML"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-widgets/core-block-html/"
order: 198
depth: 3
last_modified: "December 21, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/packages/block-library/src/html/README.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-widgets/core-block-form/"
next: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-widgets/core-block-latest-comments/"
---
# Custom HTML

 Add custom HTML code and preview it as you edit.

 * **Name:** `core/html`
 * **Category:** [widgets](index.md)
 * **API Version:** [3](../../block-api/block-api-versions/index.md)
 * **Block Type:** [Static](../../../getting-started/fundamentals/static-dynamic-rendering.md)
   (saved in post content)
 * **Keywords:** `embed`

## Attributes
_Defined via the [`attributes`](../../block-api/block-attributes.md)
property in block.json._

| Attribute | [Type](../../block-api/block-attributes.md#type-validation) | [Default](../../block-api/block-attributes.md#default-value) | Description |
| ---       | --- | --- | --- |
| `content` | `string` | — | [Role](../../block-api/block-attributes.md#role): `local` |

## Supports
_Defined via the [`supports`](../../block-api/block-supports.md)
property in block.json._

 * [`customClassName`](../../block-api/block-supports.md#customclassname):
   `false`
 * [`className`](../../block-api/block-supports.md#classname):
   `false`
 * [`html`](../../block-api/block-supports.md#html):
   `false`
 * [`interactivity`](../../block-api/block-supports.md#interactivity):
    - `clientNavigation`: `true`
 * [`listView`](../../block-api/block-supports.md#listview):
   `true`
 * `customCSS`: `false`
 * [`visibility`](../../block-api/block-supports.md#visibility):
   `false`

## Block Markup
This is a [**static block**](../../../getting-started/fundamentals/static-dynamic-rendering.md).
The markup is saved directly in the post content.

```html
<!-- wp:core/html -->
<h1>Some HTML code</h1>
<div>This is a div</div>
<!-- /wp:core/html -->
```

## Source
 * [block.json](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/html/block.json)
   ([reference](../../block-api/block-metadata.md))
 * [Source directory](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/html/)
   — browse the `edit` and `save` source files, `index.php`, and more.
