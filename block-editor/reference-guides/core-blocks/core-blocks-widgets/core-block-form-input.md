---
title: "Input Field"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-widgets/core-block-form-input/"
order: 194
depth: 3
last_modified: "August 27, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/packages/block-library/src/form-input/README.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-widgets/core-block-categories/"
next: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-widgets/core-block-form-submission-notification/"
---
# Input Field

This block is **experimental** and may change or be removed without notice.

The basic building block for forms.

 * **Name:** `core/form-input`
 * **Category:** [widgets](index.md)
 * **API Version:** [3](../../block-api/block-api-versions/index.md)
 * **Block Type:** [Hybrid](../../../getting-started/fundamentals/static-dynamic-rendering.md)
   (static save + server enhancements)
 * **Keywords:** `input`, `form`

## Block Relationships
**[Ancestor](../../block-api/block-metadata.md#ancestor)
blocks:**
 – [`core/form`](core-block-form.md)

## Attributes
_Defined via the [`attributes`](../../block-api/block-attributes.md)
property in block.json._

| Attribute               | [Type](../../block-api/block-attributes.md#type-validation) | [Default](../../block-api/block-attributes.md#default-value) | Description |
| ---                     | --- | --- | --- |
| `type`                  | `string` | `"text"` | — |
| `name`                  | `string` | — | — |
| `label`                 | `rich-text` | `"Label"` | [Source](../../block-api/block-attributes.md#value-source): `rich-text`. [Selector](../../block-api/block-attributes.md#value-source): `.wp-block-form-input__label-content`. [Role](../../block-api/block-attributes.md#role): `content` |
| `inlineLabel`           | `boolean` | `false` | — |
| `required`              | `boolean` | `false` | [Source](../../block-api/block-attributes.md#value-source): `attribute`. [Selector](../../block-api/block-attributes.md#value-source): `.wp-block-form-input__input`. [HTML attr](../../block-api/block-attributes.md#attribute-source): `required` |
| `placeholder`           | `string` | — | [Source](../../block-api/block-attributes.md#value-source): `attribute`. [Selector](../../block-api/block-attributes.md#value-source): `.wp-block-form-input__input`. [HTML attr](../../block-api/block-attributes.md#attribute-source): `placeholder`. [Role](../../block-api/block-attributes.md#role): `content` |
| `value`                 | `string` | `""` | [Source](../../block-api/block-attributes.md#value-source): `attribute`. [Selector](../../block-api/block-attributes.md#value-source): `input`. [HTML attr](../../block-api/block-attributes.md#attribute-source): `value` |
| `visibilityPermissions` | `string` | `"all"` | — |

## Supports
_Defined via the [`supports`](../../block-api/block-supports.md)
property in block.json._

 * [`anchor`](../../block-api/block-supports.md#anchor):
   `true`
 * [`reusable`](../../block-api/block-supports.md#reusable):
   `false`
 * [`spacing`](../../block-api/block-supports.md#spacing):
    - `margin`: `["top","bottom"]`

## Block Markup
This is a [**hybrid block**](../../../getting-started/fundamentals/static-dynamic-rendering.md).
It saves static markup that the server may enhance during rendering.

```html
<!-- wp:form-input -->
<div class="wp-block-form-input"><label class="wp-block-form-input__label"><span class="wp-block-form-input__label-content">Label</span><input class="wp-block-form-input__input" type="text" name="label" aria-required="false"/></label></div>
<!-- /wp:form-input -->

<!-- wp:form-input {"type":"email"} -->
<div class="wp-block-form-input"><label class="wp-block-form-input__label"><span class="wp-block-form-input__label-content">Label</span><input class="wp-block-form-input__input" type="email" name="label" aria-required="false"/></label></div>
<!-- /wp:form-input -->

<!-- wp:form-input {"type":"number"} -->
<div class="wp-block-form-input"><label class="wp-block-form-input__label"><span class="wp-block-form-input__label-content">Label</span><input class="wp-block-form-input__input" type="number" name="label" aria-required="false"/></label></div>
<!-- /wp:form-input -->

<!-- wp:form-input {"type":"tel"} -->
<div class="wp-block-form-input"><label class="wp-block-form-input__label"><span class="wp-block-form-input__label-content">Label</span><input class="wp-block-form-input__input" type="tel" name="label" aria-required="false"/></label></div>
<!-- /wp:form-input -->

<!-- wp:form-input {"type":"url"} -->
<div class="wp-block-form-input"><label class="wp-block-form-input__label"><span class="wp-block-form-input__label-content">Label</span><input class="wp-block-form-input__input" type="url" name="label" aria-required="false"/></label></div>
<!-- /wp:form-input -->
```

## Source
 * [block.json](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/form-input/block.json)
   ([reference](../../block-api/block-metadata.md))
 * [Source directory](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src/form-input/)
   — browse the `edit` and `save` source files, `index.php`, and more.
