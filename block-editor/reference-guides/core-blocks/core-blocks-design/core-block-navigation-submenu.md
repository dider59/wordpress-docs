---
title: "Submenu"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-design/core-block-navigation-submenu/"
order: 93
depth: 3
last_modified: "December 21, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/packages/block-library/src/navigation-submenu/README.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-design/core-block-navigation-overlay-close/"
next: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-design/core-block-nextpage/"
---
# Submenu

 Add a submenu to your navigation.

 * **Name:** `core/navigation-submenu`
 * **Category:** [design](index.md)
 * **API Version:** [3](../../block-api/block-api-versions/index.md)
 * **Block Type:** [Hybrid](../../../getting-started/fundamentals/static-dynamic-rendering.md)
   (static save + server enhancements)

## Block Relationships
**[Parent](../../block-api/block-metadata.md#parent)
blocks (direct):**
 – [`core/navigation`](../core-blocks-theme/core-block-navigation.md)

## Attributes
_Defined via the [`attributes`](../../block-api/block-attributes.md)
property in block.json._

| Attribute         | [Type](../../block-api/block-attributes.md#type-validation) | [Default](../../block-api/block-attributes.md#default-value) | Description |
| ---               | --- | --- | --- |
| `label`           | `string` | — | [Role](../../block-api/block-attributes.md#role): `content` |
| `type`            | `string` | — | — |
| `description`     | `string` | — | — |
| `rel`             | `string` | — | — |
| `id`              | `number` | — | — |
| `opensInNewTab`   | `boolean` | `false` | — |
| `url`             | `string` | — | [Role](../../block-api/block-attributes.md#role): `content` |
| `title`           | `string` | — | — |
| `kind`            | `string` | — | — |
| `isTopLevelItem`  | `boolean` | — | — |
| `isParentSubmenu` | `boolean` | `true` | — |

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
 * [`shadow`](../../block-api/block-supports.md#shadow):
   `true`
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
 * `openSubmenusOnClick`
 * `submenuVisibility`
 * `style`

**Provides context:**

 * `core/isInsideSubmenu`  attribute `isParentSubmenu`

## CSS Selectors
_Defined via the [`selectors`](../../block-api/block-selectors.md)
property in block.json._

 * **shadow**: `.wp-block-navigation-submenu > .wp-block-navigation__submenu-container`

## Block Markup
This is a [**hybrid block**](../../../getting-started/fundamentals/static-dynamic-rendering.md).
It saves static markup that the server may enhance during rendering.

```html
<!-- wp:navigation-submenu {"label":"A fine submenu","isTopLevelItem":true} -->
<!-- wp:navigation-link {"label":"WordPress","url":"https://wordpress.org/"} -->
<!-- /wp:navigation-link -->
<!-- /wp:navigation-submenu -->
```

## Source
 * [block.json](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/navigation-submenu/block.json)
   ([reference](../../block-api/block-metadata.md))
 * [Source directory](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/navigation-submenu/)
   — browse the `edit` and `save` source files, `index.php`, and more.
