---
title: "Social Icons"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-widgets/core-block-social-links/"
order: 207
depth: 3
last_modified: "December 21, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/packages/block-library/src/social-links/README.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-widgets/core-block-social-link/"
next: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-widgets/core-block-tag-cloud/"
---
# Social Icons

 Display icons linking to your social profiles or sites.

 * **Name:** `core/social-links`
 * **Category:** [widgets](index.md)
 * **API Version:** [3](../../block-api/block-api-versions/index.md)
 * **Block Type:** [Static](../../../getting-started/fundamentals/static-dynamic-rendering.md)
   (saved in post content)
 * **Keywords:** `links`

## Block Relationships
**[Allowed](../../block-api/block-metadata.md#allowed-blocks)
inner blocks:**
 – [`core/social-link`](core-block-social-link.md)

## Attributes
_Defined via the [`attributes`](../../block-api/block-attributes.md)
property in block.json._

| Attribute                   | [Type](../../block-api/block-attributes.md#type-validation) | [Default](../../block-api/block-attributes.md#default-value) | Description |
| ---                         | --- | --- | --- |
| `iconColor`                 | `string` | — | — |
| `customIconColor`           | `string` | — | — |
| `iconColorValue`            | `string` | — | — |
| `iconBackgroundColor`       | `string` | — | — |
| `customIconBackgroundColor` | `string` | — | — |
| `iconBackgroundColorValue`  | `string` | — | — |
| `openInNewTab`              | `boolean` | `false` | — |
| `showLabels`                | `boolean` | `false` | — |
| `size`                      | `string` | — | — |

## Supports
_Defined via the [`supports`](../../block-api/block-supports.md)
property in block.json._

 * [`align`](../../block-api/block-supports.md#align):
   `"left"`, `"center"`, `"right"`
 * [`anchor`](../../block-api/block-supports.md#anchor):
   `true`
 * [`html`](../../block-api/block-supports.md#html):
   `false`
 * [`layout`](../../block-api/block-supports.md#layout):
    - [`allowSwitching`](../../block-api/block-supports.md#layout-allowswitching):
      `false`
    - [`allowInheriting`](../../block-api/block-supports.md#layout-allowinheriting):
      `false`
    - [`allowVerticalAlignment`](../../block-api/block-supports.md#layout-allowverticalalignment):
      `false`
    - [`default`](../../block-api/block-supports.md#layout-default):
      `{"type":"flex"}`
 * [`background`](../../block-api/block-supports.md#background):
    - `gradient`: `true`
 * [`color`](../../block-api/block-supports.md#color):
    - [`enableContrastChecker`](../../block-api/block-supports.md#color-enablecontrastchecker):
      `false`
    - [`background`](../../block-api/block-supports.md#color-background):
      `true`
    - [`gradients`](../../block-api/block-supports.md#color-gradients):
      `true`
    - [`text`](../../block-api/block-supports.md#color-text):
      `false`
 * [`spacing`](../../block-api/block-supports.md#spacing):
    - `blockGap`: `["horizontal","vertical"]`
    - `margin`: `true`
    - `padding`: `true`
    - `units`: `["px","em","rem","vh","vw"]`
 * [`interactivity`](../../block-api/block-supports.md#interactivity):
    - `clientNavigation`: `true`
 * [`shadow`](../../block-api/block-supports.md#shadow):
   `true`
 * [`contentRole`](../../block-api/block-supports.md#contentrole):
   `true`
 * [`listView`](../../block-api/block-supports.md#listview):
   `true`

## Context
_Defined via the [`usesContext` and `providesContext`](../../block-api/block-context.md)
properties in block.json._

**Provides context:**

 * `openInNewTab`  attribute `openInNewTab`
 * `showLabels`  attribute `showLabels`
 * `iconColor`  attribute `iconColor`
 * `iconColorValue`  attribute `iconColorValue`
 * `iconBackgroundColor`  attribute `iconBackgroundColor`
 * `iconBackgroundColorValue`  attribute `iconBackgroundColorValue`

## Block Styles
_Defined via the [`styles`](../../block-api/block-styles.md)
property in block.json._

| Style Name   | Label      | Default |
| ---          | ---        | --- |
| `default`    | Default    | Yes |
| `logos-only` | Logos Only | No |
| `pill-shape` | Pill Shape | No |

## Block Markup
This is a [**static block**](../../../getting-started/fundamentals/static-dynamic-rendering.md).
The markup is saved directly in the post content.

```html
<!-- wp:social-links -->
<ul class="wp-block-social-links"><!-- wp:social-link {"service":"mastodon","url":"https://mastodon.social/@marcuskaz"} /--></ul>
<!-- /wp:social-links -->
```

## Source
 * [block.json](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/social-links/block.json)
   ([reference](../../block-api/block-metadata.md))
 * [Source directory](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/social-links/)
   — browse the `edit` and `save` source files, `index.php`, and more.
