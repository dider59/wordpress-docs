---
title: "Navigation Link"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-design/core-block-navigation-link/"
order: 91
depth: 3
last_modified: "December 21, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/packages/block-library/src/navigation-link/README.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-design/core-block-more/"
next: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-design/core-block-navigation-overlay-close/"
---
# Navigation Link

 Add a page, link, or another item to your navigation.

 * **Name:** `core/navigation-link`
 * **Category:** [design](index.md)
 * **API Version:** [3](../../block-api/block-api-versions/index.md)
 * **Block Type:** [Hybrid](../../../getting-started/fundamentals/static-dynamic-rendering.md)
   (static save + server enhancements)

## Block Relationships
**[Parent](../../block-api/block-metadata.md#parent)
blocks (direct):**
 – [`core/navigation`](../core-blocks-theme/core-block-navigation.md)

**[Allowed](../../block-api/block-metadata.md#allowed-blocks)
inner blocks:**
 – [`core/navigation-link`](core-block-navigation-link.md)
 – [`core/navigation-submenu`](core-block-navigation-submenu.md)
 – [`core/page-list`](../core-blocks-widgets/core-block-page-list.md)

## Attributes
_Defined via the [`attributes`](../../block-api/block-attributes.md)
property in block.json._

| Attribute        | [Type](../../block-api/block-attributes.md#type-validation) | [Default](../../block-api/block-attributes.md#default-value) | Description |
| ---              | --- | --- | --- |
| `label`          | `string` | — | [Role](../../block-api/block-attributes.md#role): `content` |
| `type`           | `string` | — | — |
| `description`    | `string` | — | — |
| `rel`            | `string` | — | — |
| `id`             | `number` | — | — |
| `opensInNewTab`  | `boolean` | `false` | — |
| `url`            | `string` | — | [Role](../../block-api/block-attributes.md#role): `content` |
| `title`          | `string` | — | — |
| `kind`           | `string` | — | — |
| `isTopLevelLink` | `boolean` | — | — |

## Supports
_Defined via the [`supports`](../../block-api/block-supports.md)
property in block.json._

 * [`anchor`](../../block-api/block-supports.md#anchor):
   `true`
 * [`reusable`](../../block-api/block-supports.md#reusable):
   `false`
 * [`html`](../../block-api/block-supports.md#html):
   `false`
 * [`typography`](../../block-api/block-supports.md#typography):
    - [`fontSize`](../../block-api/block-supports.md#typography-fontsize):
      `true`
    - [`lineHeight`](../../block-api/block-supports.md#typography-lineheight):
      `true`
 * [`renaming`](../../block-api/block-supports.md#renaming):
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
 * `maxNestingLevel`
 * `style`

## CSS Selectors
_Defined via the [`selectors`](../../block-api/block-selectors.md)
property in block.json._

 * **states**:
    - -current: `.wp-block-navigation .current-menu-item`

## Block Markup
This is a [**hybrid block**](../../../getting-started/fundamentals/static-dynamic-rendering.md).
It saves static markup that the server may enhance during rendering.

```html
<!-- wp:navigation-link {"label":"WordPress","url":"https://wordpress.org/"} -->
<!-- /wp:navigation-link -->
```

## Source
 * [block.json](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/navigation-link/block.json)
   ([reference](../../block-api/block-metadata.md))
 * [Source directory](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/navigation-link/)
   — browse the `edit` and `save` source files, `index.php`, and more.
