---
title: "Accordion Panel"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-design/core-block-accordion-panel/"
order: 81
depth: 3
last_modified: "December 17, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/packages/block-library/src/accordion-panel/README.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-design/core-block-accordion-item/"
next: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-design/core-block-accordion/"
---
# Accordion Panel

 Contain the hidden or revealed content beneath the heading.

 * **Name:** `core/accordion-panel`
 * **Category:** [design](index.md)
 * **API Version:** [3](../../block-api/block-api-versions/index.md)
 * **Block Type:** [Static](../../../getting-started/fundamentals/static-dynamic-rendering.md)
   (saved in post content)

## Block Relationships
**[Parent](../../block-api/block-metadata.md#parent)
blocks (direct):**
 – [`core/accordion-item`](core-block-accordion-item.md)

## Attributes
_Defined via the [`attributes`](../../block-api/block-attributes.md)
property in block.json._

| Attribute      | [Type](../../block-api/block-attributes.md#type-validation) | [Default](../../block-api/block-attributes.md#default-value) | Description |
| ---            | --- | --- | --- |
| `templateLock` | `string \| boolean` | `false` | [Enum](../../block-api/block-attributes.md#enum-validation): `all`, `insert`, `contentOnly`, `false` |

## Supports
_Defined via the [`supports`](../../block-api/block-supports.md)
property in block.json._

 * [`html`](../../block-api/block-supports.md#html):
   `false`
 * [`background`](../../block-api/block-supports.md#background):
    - `backgroundImage`: `true`
    - `backgroundSize`: `true`
    - `gradient`: `true`
 * [`color`](../../block-api/block-supports.md#color):
    - [`background`](../../block-api/block-supports.md#color-background):
      `true`
    - [`gradients`](../../block-api/block-supports.md#color-gradients):
      `true`
    - [`link`](../../block-api/block-supports.md#color-link):
      `true`
    - [`heading`](../../block-api/block-supports.md#color-heading):
      `true`
    - [`button`](../../block-api/block-supports.md#color-button):
      `true`
 * [`interactivity`](../../block-api/block-supports.md#interactivity):
   `true`
 * [`spacing`](../../block-api/block-supports.md#spacing):
    - `padding`: `true`
    - `blockGap`: `true`
 * [`typography`](../../block-api/block-supports.md#typography):
    - [`fontSize`](../../block-api/block-supports.md#typography-fontsize):
      `true`
    - [`lineHeight`](../../block-api/block-supports.md#typography-lineheight):
      `true`
 * [`shadow`](../../block-api/block-supports.md#shadow):
   `true`
 * [`layout`](../../block-api/block-supports.md#layout):
    - [`allowEditing`](../../block-api/block-supports.md#layout-allowediting):
      `false`
 * [`visibility`](../../block-api/block-supports.md#visibility):
   `false`
 * [`contentRole`](../../block-api/block-supports.md#contentrole):
   `true`
 * [`allowedBlocks`](../../block-api/block-supports.md#allowedblocks):
   `true`
 * [`lock`](../../block-api/block-supports.md#lock):
   `false`

## Context
_Defined via the [`usesContext` and `providesContext`](../../block-api/block-context.md)
properties in block.json._

**Uses context:**

 * `core/accordion-open-by-default`

## Block Markup
This is a [**static block**](../../../getting-started/fundamentals/static-dynamic-rendering.md).
The markup is saved directly in the post content.

```html
<!-- wp:accordion-panel -->
<div role="region" class="wp-block-accordion-panel">
    <!-- wp:paragraph -->
    <p>Accordion  Panel Content</p>
    <!-- /wp:paragraph -->
</div>
<!-- /wp:accordion-panel -->
```

## Source
 * [block.json](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/accordion-panel/block.json)
   ([reference](../../block-api/block-metadata.md))
 * [Source directory](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/accordion-panel/)
   — browse the `edit` and `save` source files, `index.php`, and more.
