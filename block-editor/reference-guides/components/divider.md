---
title: "Divider"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/components/divider/"
order: 285
depth: 2
last_modified: "December 21, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/packages/components/src/divider/README.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/components/disabled/"
next: "https://developer.wordpress.org/block-editor/reference-guides/components/draggable/"
---
# Divider

This component is deprecated. Prefer a `Separator` subcomponent such as `Menu.Separator`
when the surrounding component provides one. Otherwise write your own CSS, preferably
using the [design tokens](https://wordpress.github.io/gutenberg/?path=/docs/design-system-tokens-introduction--docs)
available in `@wordpress/theme`.

`Divider` is a layout component that separates groups of related content.

## Usage
```jsx
import {
    __experimentalDivider as Divider,
} from `@wordpress/components`;
import { Stack } from '@wordpress/ui';

function Example() {
    return (
        <Stack direction="column" gap="lg">
            <span>Some text here</span>
            <Divider />
            <span>Some more text here</span>
        </Stack>
    );
}
```

## Props
### margin: number
Adjusts all margins on the inline dimension.

 * Required: No

### marginEnd: number
Adjusts the inline-end margin.

 * Required: No

### marginStart: number
Adjusts the inline-start margin.

 * Required: No

### orientation: horizontal | vertical
Divider’s orientation. When using inside a flex container, you may need to make
sure the divider is `stretch` aligned in order for it to be visible.

 * Required: No
 * Default: `horizontal`

### Inherited props
`Divider` also inherits all of the [`Separator` props](https://ariakit.org/reference/separator#optional-props).
