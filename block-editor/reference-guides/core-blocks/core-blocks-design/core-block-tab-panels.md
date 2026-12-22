---
title: "Tab Panels"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-design/core-block-tab-panels/"
order: 99
depth: 3
last_modified: "December 21, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/packages/block-library/src/tab-panels/README.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-design/core-block-tab-panel/"
next: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-design/core-block-tab/"
---
# Tab Panels

 Container for tab panel content in a tabbed interface.

 * **Name:** `core/tab-panels`
 * **Category:** [design](index.md)
 * **API Version:** [3](../../block-api/block-api-versions/index.md)
 * **Block Type:** [Static](../../../getting-started/fundamentals/static-dynamic-rendering.md)
   (saved in post content)

## Block Relationships
**[Parent](../../block-api/block-metadata.md#parent)
blocks (direct):**
 – [`core/tabs`](core-block-tabs.md)

**[Allowed](../../block-api/block-metadata.md#allowed-blocks)
inner blocks:**
 – [`core/tab-panel`](core-block-tab-panel.md)

## Attributes
_Defined via the [`attributes`](../../block-api/block-attributes.md)
property in block.json._

_This block has no custom attributes._

## Supports
_Defined via the [`supports`](../../block-api/block-supports.md)
property in block.json._

 * [`html`](../../block-api/block-supports.md#html):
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
    - [`heading`](../../block-api/block-supports.md#color-heading):
      `true`
    - [`button`](../../block-api/block-supports.md#color-button):
      `true`
    - [`link`](../../block-api/block-supports.md#color-link):
      `true`
 * [`background`](../../block-api/block-supports.md#background):
    - `backgroundImage`: `true`
    - `backgroundSize`: `true`
    - `gradient`: `true`
 * [`shadow`](../../block-api/block-supports.md#shadow):
   `true`
 * [`spacing`](../../block-api/block-supports.md#spacing):
    - `padding`: `true`
 * [`dimensions`](../../block-api/block-supports.md#dimensions):
    - `minHeight`: `true`
 * [`typography`](../../block-api/block-supports.md#typography):
    - [`fontSize`](../../block-api/block-supports.md#typography-fontsize):
      `true`
    - [`lineHeight`](../../block-api/block-supports.md#typography-lineheight):
      `true`

## Block Markup
This is a [**static block**](../../../getting-started/fundamentals/static-dynamic-rendering.md).
The markup is saved directly in the post content.

```html
<!-- wp:tab-panels -->
<div class="wp-block-tab-panels"><!-- wp:tab-panel {"label":"Tab 1"} -->
<section role="tabpanel" tabindex="0" class="wp-block-tab-panel"><!-- wp:paragraph -->
<p>Panel 1</p>
<!-- /wp:paragraph --></section>
<!-- /wp:tab-panel --></div>
<!-- /wp:tab-panels -->
```

## Source
 * [block.json](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/tab-panels/block.json)
   ([reference](../../block-api/block-metadata.md))
 * [Source directory](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/tab-panels/)
   — browse the `edit` and `save` source files, `index.php`, and more.
