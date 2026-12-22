---
title: "ToolbarGroup"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/components/toolbar-group/"
order: 363
depth: 2
last_modified: "December 21, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/packages/components/src/toolbar/toolbar-group/README.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/components/toolbar-dropdown-menu/"
next: "https://developer.wordpress.org/block-editor/reference-guides/components/toolbar-item/"
---
# ToolbarGroup

A ToolbarGroup can be used to create subgroups of controls inside a [Toolbar](https://developer.wordpress.org/block-editor/reference-guide/components/toolbar/toolbar/).

## Usage
```jsx
import { Toolbar, ToolbarGroup, ToolbarButton } from '@wordpress/components';
import { paragraph, formatBold, formatItalic, link } from '@wordpress/icons';

function MyToolbar() {
    return (
        <Toolbar label="Options">
            <ToolbarGroup>
                <ToolbarButton icon={ paragraph } label="Paragraph" />
            </ToolbarGroup>
            <ToolbarGroup>
                <ToolbarButton icon={ formatBold } label="Bold" />
                <ToolbarButton icon={ formatItalic } label="Italic" />
                <ToolbarButton icon={ link } label="Link" />
            </ToolbarGroup>
        </Toolbar>
    );
}
```

### Props
ToolbarGroup will pass all HTML props to the underlying element.

## Related components
 * ToolbarGroup may contain [ToolbarButton](https://developer.wordpress.org/block-editor/reference-guide/components/toolbar/toolbar-button/)
   and [ToolbarItem](https://developer.wordpress.org/block-editor/reference-guide/components/toolbar/toolbar-item/)
   as children.
