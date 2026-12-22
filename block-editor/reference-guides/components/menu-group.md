---
title: "MenuGroup"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/components/menu-group/"
order: 322
depth: 2
last_modified: "December 21, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/packages/components/src/menu-group/README.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/components/keyboard-shortcuts/"
next: "https://developer.wordpress.org/block-editor/reference-guides/components/menu-item/"
---
# MenuGroup

`MenuGroup` wraps a series of related `MenuItem` components into a common section.

![MenuGroup Example](https://i0.wp.com/wordpress.org/gutenberg/files/2019/03/MenuGroup.png?ssl=1)

## Design guidelines
### Usage
A `MenuGroup` should be used to indicate that two or more individual MenuItems are
related. When other menu items exist above or below a `MenuGroup`, the group should
have a divider line between it and the adjacent item. A `MenuGroup` can optionally
include a label to describe its contents.

![MenuGroup diagram with label and dividers](https://i0.wp.com/wordpress.org/gutenberg/files/2019/03/MenuGroup-Anatomy.png?ssl=1)

 1. `MenuGroup` label
 2. `MenuGroup` dividers

## Development guidelines
### Usage
```jsx
import { MenuGroup, MenuItem } from '@wordpress/components';

const MyMenuGroup = () => (
    <MenuGroup label="Settings">
        <MenuItem>Setting 1</MenuItem>
        <MenuItem>Setting 2</MenuItem>
    </MenuGroup>
);
```

## Related Components
 * `MenuGroup`s are intended to be used in a `DropDownMenu`.
 * To use a single button in a menu, use `MenuItem`.
 * To allow users to toggle between a set of menu options, use `MenuItemsChoice`
   inside of a `MenuGroup`.
