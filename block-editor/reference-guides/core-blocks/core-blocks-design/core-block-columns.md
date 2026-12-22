---
title: "Columns"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-design/core-block-columns/"
order: 86
depth: 3
last_modified: "October 14, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/packages/block-library/src/columns/README.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-design/core-block-column/"
next: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-design/core-block-comment-template/"
---
# Columns

 Display content in multiple columns, with blocks added to each column.

 * **Name:** `core/columns`
 * **Category:** [design](index.md)
 * **API Version:** [3](../../block-api/block-api-versions/index.md)
 * **Block Type:** [Static](../../../getting-started/fundamentals/static-dynamic-rendering.md)
   (saved in post content)

## Block Relationships
**[Allowed](../../block-api/block-metadata.md#allowed-blocks)
inner blocks:**
 – [`core/column`](core-block-column.md)

## Attributes
_Defined via the [`attributes`](../../block-api/block-attributes.md)
property in block.json._

| Attribute           | [Type](../../block-api/block-attributes.md#type-validation) | [Default](../../block-api/block-attributes.md#default-value) | Description |
| ---                 | --- | --- | --- |
| `verticalAlignment` | `string` | — | — |
| `isStackedOnMobile` | `boolean` | `true` | — |
| `templateLock`      | `string \\| boolean` | — | [Enum](../../block-api/block-attributes.md#enum-validation): `all`, `insert`, `contentOnly`, `false` |

## Supports
_Defined via the [`supports`](../../block-api/block-supports.md)
property in block.json._

 * [`anchor`](../../block-api/block-supports.md#anchor):
   `true`
 * [`align`](../../block-api/block-supports.md#align):
   `"wide"`, `"full"`
 * [`html`](../../block-api/block-supports.md#html):
   `false`
 * [`color`](../../block-api/block-supports.md#color):
    - [`gradients`](../../block-api/block-supports.md#color-gradients):
      `true`
    - [`link`](../../block-api/block-supports.md#color-link):
      `true`
    - [`heading`](../../block-api/block-supports.md#color-heading):
      `true`
    - [`button`](../../block-api/block-supports.md#color-button):
      `true`
 * [`background`](../../block-api/block-supports.md#background):
    - `backgroundImage`: `true`
    - `backgroundSize`: `true`
    - `gradient`: `true`
 * [`dimensions`](../../block-api/block-supports.md#dimensions):
    - `minHeight`: `true`
    - `minWidth`: `true`
 * [`spacing`](../../block-api/block-supports.md#spacing):
    - `blockGap`: `{"__experimentalDefault":"2em","sides":["horizontal","vertical"]}`
    - `margin`: `["top","bottom"]`
    - `padding`: `true`
 * [`layout`](../../block-api/block-supports.md#layout):
    - [`allowSwitching`](../../block-api/block-supports.md#layout-allowswitching):
      `false`
    - [`allowInheriting`](../../block-api/block-supports.md#layout-allowinheriting):
      `false`
    - [`allowEditing`](../../block-api/block-supports.md#layout-allowediting):
      `false`
    - [`default`](../../block-api/block-supports.md#layout-default):
      `{"type":"flex","flexWrap":"nowrap"}`
 * [`typography`](../../block-api/block-supports.md#typography):
    - [`fontSize`](../../block-api/block-supports.md#typography-fontsize):
      `true`
    - [`lineHeight`](../../block-api/block-supports.md#typography-lineheight):
      `true`
 * [`interactivity`](../../block-api/block-supports.md#interactivity):
    - `clientNavigation`: `true`
 * [`shadow`](../../block-api/block-supports.md#shadow):
   `true`

## Block Markup
This is a [**static block**](../../../getting-started/fundamentals/static-dynamic-rendering.md).
The markup is saved directly in the post content.

```html
<!-- wp:columns {"backgroundColor":"secondary"} -->
<div class="wp-block-columns has-background has-secondary-background-color">
    <!-- wp:column -->
    <div class="wp-block-column">
        <!-- wp:paragraph -->
        <p>Column One, Paragraph One</p>
        <!-- /wp:paragraph -->
        <!-- wp:paragraph -->
        <p>Column One, Paragraph Two</p>
        <!-- /wp:paragraph -->
    </div>
    <!-- /wp:column -->
    <!-- wp:column -->
    <div class="wp-block-column">
        <!-- wp:paragraph -->
        <p>Column Two, Paragraph One</p>
        <!-- /wp:paragraph -->
        <!-- wp:paragraph -->
        <p>Column Three, Paragraph One</p>
        <!-- /wp:paragraph -->
    </div>
    <!-- /wp:column -->
</div>
<!-- /wp:columns -->
```

## Source
 * [block.json](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/columns/block.json)
   ([reference](../../block-api/block-metadata.md))
 * [Source directory](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/columns/)
   — browse the `edit` and `save` source files, `index.php`, and more.
