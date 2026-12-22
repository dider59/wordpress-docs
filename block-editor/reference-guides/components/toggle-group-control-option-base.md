---
title: "ToggleGroupControlOptionBase"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/components/toggle-group-control-option-base/"
order: 357
depth: 2
last_modified: "December 21, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/packages/components/src/toggle-group-control/toggle-group-control-option-base/README.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/components/toggle-control/"
next: "https://developer.wordpress.org/block-editor/reference-guides/components/toggle-group-control-option-icon/"
---
# ToggleGroupControlOptionBase

This feature is still experimental. “Experimental” means this is an early implementation
subject to drastic and breaking changes.

`ToggleGroupControlOptionBase` is a form component and is meant to be used as an
internal, generic component for any children of [`ToggleGroupControl`](https://developer.wordpress.org/block-editor/reference-guide/components/toggle-group-control/toggle-group-control/).

## Props
### children: ReactNode
The children elements.

 * Required: Yes

### value: string | number
The value of the `ToggleGroupControlOptionBase`.

 * Required: Yes

### showTooltip: boolean
Whether to show a tooltip when hovering over the option. The tooltip will only show
if a label for it is provided using the `aria-label` prop.

 * Required: No
