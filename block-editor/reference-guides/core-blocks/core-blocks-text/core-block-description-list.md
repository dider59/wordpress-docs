---
title: "Description List"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-text/core-block-description-list/"
order: 122
depth: 3
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/packages/block-library/src/description-list/README.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-text/core-block-description-detail/"
next: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-text/core-block-description-term/"
---
# Description List

This block is **experimental** and may change or be removed without notice.

Create a list of terms and descriptions.

 * **Name:** `core/description-list`
 * **Category:** [text](index.md)
 * **API Version:** [3](../../block-api/block-api-versions/index.md)
 * **Block Type:** [Static](../../../getting-started/fundamentals/static-dynamic-rendering.md)
   (saved in post content)
 * **Keywords:** `glossary`, `definition`, `description`

## Block Relationships
**[Allowed](../../block-api/block-metadata.md#allowed-blocks)
inner blocks:**
 – [`core/description-term`](core-block-description-term.md)
 – [`core/description-detail`](core-block-description-detail.md)

## Attributes
_Defined via the [`attributes`](../../block-api/block-attributes.md)
property in block.json._

_This block has no custom attributes._

## Supports
_Defined via the [`supports`](../../block-api/block-supports.md)
property in block.json._

 * [`anchor`](../../block-api/block-supports.md#anchor):
   `true`
 * [`html`](../../block-api/block-supports.md#html):
   `false`
 * [`typography`](../../block-api/block-supports.md#typography):
    - [`fontSize`](../../block-api/block-supports.md#typography-fontsize):
      `true`
    - [`lineHeight`](../../block-api/block-supports.md#typography-lineheight):
      `true`
 * [`color`](../../block-api/block-supports.md#color):
    - [`gradients`](../../block-api/block-supports.md#color-gradients):
      `true`
    - [`link`](../../block-api/block-supports.md#color-link):
      `true`
 * [`spacing`](../../block-api/block-supports.md#spacing):
    - `margin`: `true`
    - `padding`: `true`
 * [`interactivity`](../../block-api/block-supports.md#interactivity):
    - `clientNavigation`: `true`
 * [`listView`](../../block-api/block-supports.md#listview):
   `true`
 * [`contentRole`](../../block-api/block-supports.md#contentrole):
   `true`

## Block Markup
This is a [**static block**](../../../getting-started/fundamentals/static-dynamic-rendering.md).
The markup is saved directly in the post content.

```html
<!-- wp:description-list -->
<dl class="wp-block-description-list">
    <!-- wp:description-term -->
    <dt class="wp-block-description-term">Term A</dt>
    <!-- /wp:description-term -->

    <!-- wp:description-term -->
    <dt class="wp-block-description-term">Term B</dt>
    <!-- /wp:description-term -->

    <!-- wp:description-detail -->
    <dd class="wp-block-description-detail">Description A</dd>
    <!-- /wp:description-detail -->

    <!-- wp:description-detail -->
    <dd class="wp-block-description-detail">Description B</dd>
    <!-- /wp:description-detail -->
</dl>
<!-- /wp:description-list -->
```

## Source
 * [block.json](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/description-list/block.json)
   ([reference](../../block-api/block-metadata.md))
 * [Source directory](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/description-list/)
   — browse the `edit` and `save` source files, `index.php`, and more.
