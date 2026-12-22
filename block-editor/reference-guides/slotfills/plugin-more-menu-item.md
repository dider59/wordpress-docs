---
title: "PluginMoreMenuItem"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/slotfills/plugin-more-menu-item/"
order: 232
depth: 2
last_modified: "December 21, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/docs/reference-guides/slotfills/plugin-more-menu-item.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/slotfills/plugin-document-setting-panel/"
next: "https://developer.wordpress.org/block-editor/reference-guides/slotfills/plugin-post-publish-panel/"
---
# PluginMoreMenuItem

This slot will add a new item to the More Tools & Options section.

## Example
```javascript
import { registerPlugin } from '@wordpress/plugins';
import { PluginMoreMenuItem } from '@wordpress/editor';
import { image } from '@wordpress/icons';

const MyButtonMoreMenuItemTest = () => (
    <PluginMoreMenuItem
        icon={ image }
        onClick={ () => {
            alert( 'Button Clicked' );
        } }
    >
        More Menu Item
    </PluginMoreMenuItem>
);

registerPlugin( 'more-menu-item-test', { render: MyButtonMoreMenuItemTest } );
```

## Location
![Location](https://i0.wp.com/developer.wordpress.org/files/2026/06/plugin-more-menu-item.png?ssl=1)
