---
title: "Tab List"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-design/core-block-tab-list/"
order: 97
depth: 3
last_modified: "December 21, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/packages/block-library/src/tab-list/README.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-design/core-block-spacer/"
next: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-design/core-block-tab-panel/"
---
# Tab List

 Display the tab buttons for a tabbed interface.

 * **Name:** `core/tab-list`
 * **Category:** [design](index.md)
 * **API Version:** [3](../../block-api/block-api-versions/index.md)
 * **Block Type:** [Hybrid](../../../getting-started/fundamentals/static-dynamic-rendering.md)
   (static save + server enhancements)

## Block Relationships
**[Parent](../../block-api/block-metadata.md#parent)
blocks (direct):**
 – [`core/tabs`](core-block-tabs.md)

## Attributes
_Defined via the [`attributes`](../../block-api/block-attributes.md)
property in block.json._

| Attribute | [Type](../../block-api/block-attributes.md#type-validation) | [Default](../../block-api/block-attributes.md#default-value) | Description |
| ---       | --- | --- | --- |
| `tabs`    | `array` | `[]` | [Source](../../block-api/block-attributes.md#value-source): `query`. [Selector](../../block-api/block-attributes.md#value-source): `button` |

## Supports
_Defined via the [`supports`](../../block-api/block-supports.md)
property in block.json._

 * [`html`](../../block-api/block-supports.md#html):
   `false`
 * [`ariaLabel`](../../block-api/block-supports.md#arialabel):
   `true`
 * [`visibility`](../../block-api/block-supports.md#visibility):
   `false`
 * [`lock`](../../block-api/block-supports.md#lock):
   `false`
 * [`background`](../../block-api/block-supports.md#background):
    - `backgroundImage`: `true`
    - `backgroundSize`: `true`
    - `gradient`: `true`
 * [`color`](../../block-api/block-supports.md#color):
    - [`background`](../../block-api/block-supports.md#color-background):
      `true`
    - [`text`](../../block-api/block-supports.md#color-text):
      `true`
 * [`typography`](../../block-api/block-supports.md#typography):
    - [`fontSize`](../../block-api/block-supports.md#typography-fontsize):
      `true`
    - [`lineHeight`](../../block-api/block-supports.md#typography-lineheight):
      `true`
 * [`layout`](../../block-api/block-supports.md#layout):
    - [`default`](../../block-api/block-supports.md#layout-default):
      `{"type":"flex","flexWrap":"wrap"}`
    - [`allowVerticalAlignment`](../../block-api/block-supports.md#layout-allowverticalalignment):
      `false`
    - [`allowOrientation`](../../block-api/block-supports.md#layout-alloworientation):
      `false`
    - [`allowWrap`](../../block-api/block-supports.md#layout-allowwrap):
      `false`
 * [`spacing`](../../block-api/block-supports.md#spacing):
    - `padding`: `true`
    - `blockGap`: `true`
 * [`shadow`](../../block-api/block-supports.md#shadow):
   `true`

## Context
_Defined via the [`usesContext` and `providesContext`](../../block-api/block-context.md)
properties in block.json._

**Uses context:**

 * `core/tabs-list`

## CSS Selectors
_Defined via the [`selectors`](../../block-api/block-selectors.md)
property in block.json._

 * **background**: `.wp-block-tab-list button`
 * **border**: `.wp-block-tab-list button`
 * **shadow**: `.wp-block-tab-list button`
 * **color**:
    - background: `.wp-block-tab-list button`
    - text: `.wp-block-tab-list button`
 * **spacing**:
    - padding: `.wp-block-tab-list button`

## Block Markup
This is a [**hybrid block**](../../../getting-started/fundamentals/static-dynamic-rendering.md).
It saves static markup that the server may enhance during rendering.

```html
<!-- wp:tab-list -->
<div role="tablist" class="wp-block-tab-list"><button type="button" role="tab">Tab 1</button><button type="button" role="tab">Tab 2</button></div>
<!-- /wp:tab-list -->
```

## Source
 * [block.json](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/tab-list/block.json)
   ([reference](../../block-api/block-metadata.md))
 * [Source directory](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/tab-list/)
   — browse the `edit` and `save` source files, `index.php`, and more.
