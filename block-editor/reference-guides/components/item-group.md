---
title: "ItemGroup"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/components/item-group/"
order: 319
depth: 2
last_modified: "December 21, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/packages/components/src/item-group/item-group/README.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/components/isolated-event-container/"
next: "https://developer.wordpress.org/block-editor/reference-guides/components/item/"
---
# ItemGroup

This feature is still experimental. “Experimental” means this is an early implementation
subject to drastic and breaking changes.

`ItemGroup` displays a list of `Item`s grouped and styled together.

## Usage
`ItemGroup` should be used in combination with the [`Item` sub-component](https://developer.wordpress.org/block-editor/reference-guide/components/item-group/item/).

```jsx
import {
    __experimentalItemGroup as ItemGroup,
    __experimentalItem as Item,
} from '@wordpress/components';

function Example() {
    return (
        <ItemGroup>
            <Item>Code</Item>
            <Item>is</Item>
            <Item>Poetry</Item>
        </ItemGroup>
    );
}
```

## Props
### isBordered: boolean
Renders borders around each items.

 * Required: No
 * Default: `false`

### isRounded: boolean
Renders with rounded corners.

 * Required: No
 * Default: `true`

### isSeparated: boolean
Renders items individually. Even if `isBordered` is `false`, a border in between
each item will be still be displayed.

 * Required: No
 * Default: `false`

### size: ‘small’ | ‘medium’ | ‘large’
Determines the amount of padding within the component.
 When not defined, it defaults to the value from the context (which is `medium`
by default).

 * Required: No
 * Default: `medium`

### Context
The [`Item` sub-component](https://developer.wordpress.org/block-editor/reference-guide/components/item-group/item/)
is connected to `<ItemGroup />` using [Context](https://reactjs.org/docs/context.html).
Therefore, `Item` receives the `size` prop from the `ItemGroup` parent component.

In the following example, the `<Item />` will render with a size of `small`:

```jsx
import {
    __experimentalItemGroup as ItemGroup,
    __experimentalItem as Item,
} from '@wordpress/components';

const Example = () => (
    <ItemGroup size="small">
        <Item>Item text</Item>
    </ItemGroup>
);
```
