---
title: "Buttons"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-design/core-block-buttons/"
order: 84
depth: 3
last_modified: "October 14, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/packages/block-library/src/buttons/README.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-design/core-block-button/"
next: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-design/core-block-column/"
---
# Buttons

 Prompt visitors to take action with a group of button-style links.

 * **Name:** `core/buttons`
 * **Category:** [design](index.md)
 * **API Version:** [3](../../block-api/block-api-versions/index.md)
 * **Block Type:** [Static](../../../getting-started/fundamentals/static-dynamic-rendering.md)
   (saved in post content)
 * **Keywords:** `link`

## Block Relationships
**[Allowed](../../block-api/block-metadata.md#allowed-blocks)
inner blocks:**
 – [`core/button`](core-block-button.md)

## Attributes
_Defined via the [`attributes`](../../block-api/block-attributes.md)
property in block.json._

_This block has no custom attributes._

## Supports
_Defined via the [`supports`](../../block-api/block-supports.md)
property in block.json._

 * [`anchor`](../../block-api/block-supports.md#anchor):
   `true`
 * [`align`](../../block-api/block-supports.md#align):
   `"wide"`, `"full"`
 * [`html`](../../block-api/block-supports.md#html):
   `false`
 * [`background`](../../block-api/block-supports.md#background):
    - `backgroundImage`: `true`
    - `backgroundSize`: `true`
    - `gradient`: `true`
 * [`color`](../../block-api/block-supports.md#color):
    - [`gradients`](../../block-api/block-supports.md#color-gradients):
      `true`
    - [`text`](../../block-api/block-supports.md#color-text):
      `false`
 * [`spacing`](../../block-api/block-supports.md#spacing):
    - `blockGap`: `["horizontal","vertical"]`
    - `padding`: `true`
    - `margin`: `["top","bottom"]`
 * [`typography`](../../block-api/block-supports.md#typography):
    - [`fontSize`](../../block-api/block-supports.md#typography-fontsize):
      `true`
    - [`lineHeight`](../../block-api/block-supports.md#typography-lineheight):
      `true`
 * [`dimensions`](../../block-api/block-supports.md#dimensions):
    - `minHeight`: `true`
    - `minWidth`: `true`
 * [`layout`](../../block-api/block-supports.md#layout):
    - [`allowSwitching`](../../block-api/block-supports.md#layout-allowswitching):
      `false`
    - [`allowInheriting`](../../block-api/block-supports.md#layout-allowinheriting):
      `false`
    - [`default`](../../block-api/block-supports.md#layout-default):
      `{"type":"flex"}`
 * [`interactivity`](../../block-api/block-supports.md#interactivity):
    - `clientNavigation`: `true`
 * [`listView`](../../block-api/block-supports.md#listview):
   `true`
 * [`contentRole`](../../block-api/block-supports.md#contentrole):
   `true`
 * [`shadow`](../../block-api/block-supports.md#shadow):
   `true`

## Block Markup
This is a [**static block**](../../../getting-started/fundamentals/static-dynamic-rendering.md).
The markup is saved directly in the post content.

```html
<!-- wp:buttons {"align":"wide","layout":{"type":"flex","justifyContent":"center"}} -->
<div class="wp-block-buttons alignwide">
    <!-- wp:button -->
    <div class="wp-block-button"><a class="wp-block-button__link wp-element-button">My button 1</a></div>
    <!-- /wp:button -->

    <!-- wp:button -->
    <div class="wp-block-button"><a class="wp-block-button__link wp-element-button">My button 2</a></div>
    <!-- /wp:button -->

    <!-- wp:button {"tagName":"a"} -->
    <div class="wp-block-button"><a class="wp-block-button__link wp-element-button">My button 3</a></div>
    <!-- /wp:button -->

    <!-- wp:button {"tagName":"button"} -->
    <div class="wp-block-button"><button type="button" class="wp-block-button__link wp-element-button">My button 4</button></div>
    <!-- /wp:button -->
</div>
<!-- /wp:buttons -->
```

## Source
 * [block.json](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/buttons/block.json)
   ([reference](../../block-api/block-metadata.md))
 * [Source directory](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/buttons/)
   — browse the `edit` and `save` source files, `index.php`, and more.
