---
title: "Page List Item"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-widgets/core-block-page-list-item/"
order: 201
depth: 3
last_modified: "December 21, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/packages/block-library/src/page-list-item/README.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-widgets/core-block-latest-posts/"
next: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-widgets/core-block-page-list/"
---
# Page List Item

 Display a page inside a list of all pages.

 * **Name:** `core/page-list-item`
 * **Category:** [widgets](index.md)
 * **API Version:** [3](../../block-api/block-api-versions/index.md)
 * **Block Type:** [Dynamic](../../../getting-started/fundamentals/static-dynamic-rendering.md)
   (server-rendered)
 * **Keywords:** `page`, `menu`, `navigation`

## Block Relationships
**[Parent](../../block-api/block-metadata.md#parent)
blocks (direct):**
 – [`core/page-list`](core-block-page-list.md)

## Attributes
_Defined via the [`attributes`](../../block-api/block-attributes.md)
property in block.json._

| Attribute     | [Type](../../block-api/block-attributes.md#type-validation) | [Default](../../block-api/block-attributes.md#default-value) | Description |
| ---           | --- | --- | --- |
| `id`          | `number` | — | — |
| `label`       | `string` | — | — |
| `title`       | `string` | — | — |
| `link`        | `string` | — | — |
| `hasChildren` | `boolean` | — | — |

## Supports
_Defined via the [`supports`](../../block-api/block-supports.md)
property in block.json._

 * [`contentRole`](../../block-api/block-supports.md#contentrole):
   `true`
 * [`anchor`](../../block-api/block-supports.md#anchor):
   `true`
 * [`reusable`](../../block-api/block-supports.md#reusable):
   `false`
 * [`html`](../../block-api/block-supports.md#html):
   `false`
 * [`lock`](../../block-api/block-supports.md#lock):
   `false`
 * [`inserter`](../../block-api/block-supports.md#inserter):
   `false`
 * [`interactivity`](../../block-api/block-supports.md#interactivity):
    - `clientNavigation`: `true`

## Context
_Defined via the [`usesContext` and `providesContext`](../../block-api/block-context.md)
properties in block.json._

**Uses context:**

 * `textColor`
 * `customTextColor`
 * `backgroundColor`
 * `customBackgroundColor`
 * `overlayTextColor`
 * `customOverlayTextColor`
 * `overlayBackgroundColor`
 * `customOverlayBackgroundColor`
 * `fontSize`
 * `customFontSize`
 * `showSubmenuIcon`
 * `style`
 * `openSubmenusOnClick`
 * `submenuVisibility`

## Block Markup
This is a [**dynamic block**](../../../getting-started/fundamentals/static-dynamic-rendering.md).
It is rendered on the server and does not save HTML in post content.

In post content, it is stored as a block comment:

```html
<!-- wp:core/page-list-item {"id":"1","label":"Page","link":"https://example.com","hasChildren":"false"} /-->
```

## Source
 * [block.json](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/page-list-item/block.json)
   ([reference](../../block-api/block-metadata.md))
 * [Source directory](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/page-list-item/)
   — browse the `edit` and `save` source files, `index.php`, and more.
