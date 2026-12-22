---
title: "More"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-design/core-block-more/"
order: 90
depth: 3
last_modified: "December 21, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/packages/block-library/src/more/README.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-design/core-block-home-link/"
next: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-design/core-block-navigation-link/"
---
# More

 Content before this block is shown in the excerpt on blog and archive pages. Where
a theme shows the full content instead, visitors get a “Read more” link to the rest
of the post.

 * **Name:** `core/more`
 * **Category:** [design](index.md)
 * **API Version:** [3](../../block-api/block-api-versions/index.md)
 * **Block Type:** [Static](../../../getting-started/fundamentals/static-dynamic-rendering.md)
   (saved in post content)
 * **Keywords:** `read more`

## Attributes
_Defined via the [`attributes`](../../block-api/block-attributes.md)
property in block.json._

| Attribute    | [Type](../../block-api/block-attributes.md#type-validation) | [Default](../../block-api/block-attributes.md#default-value) | Description |
| ---          | --- | --- | --- |
| `customText` | `string` | `""` | [Role](../../block-api/block-attributes.md#role): `content` |
| `noTeaser`   | `boolean` | `false` | — |

## Supports
_Defined via the [`supports`](../../block-api/block-supports.md)
property in block.json._

 * [`customClassName`](../../block-api/block-supports.md#customclassname):
   `false`
 * [`className`](../../block-api/block-supports.md#classname):
   `false`
 * [`html`](../../block-api/block-supports.md#html):
   `false`
 * [`multiple`](../../block-api/block-supports.md#multiple):
   `false`
 * [`visibility`](../../block-api/block-supports.md#visibility):
   `false`
 * [`interactivity`](../../block-api/block-supports.md#interactivity):
    - `clientNavigation`: `true`
 * `customCSS`: `false`

## Block Markup
This is a [**static block**](../../../getting-started/fundamentals/static-dynamic-rendering.md).
The markup is saved directly in the post content.

```html
<!-- wp:core/more -->
<!--more-->
<!-- /wp:core/more -->
```

## Source
 * [block.json](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/more/block.json)
   ([reference](../../block-api/block-metadata.md))
 * [Source directory](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/more/)
   — browse the `edit` and `save` source files, `index.php`, and more.
