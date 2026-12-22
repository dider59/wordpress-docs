---
title: "PluginBlockSettingsMenuItem"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/slotfills/plugin-block-settings-menu-item/"
order: 230
depth: 2
last_modified: "December 21, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/docs/reference-guides/slotfills/plugin-block-settings-menu-item.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/slotfills/main-dashboard-button/"
next: "https://developer.wordpress.org/block-editor/reference-guides/slotfills/plugin-document-setting-panel/"
---
# PluginBlockSettingsMenuItem

This slot allows for adding a new item into the More Options area.
 This will either appear in the controls for each block or at the Top Toolbar depending
on the users setting.

## Example
```javascript
import { registerPlugin } from '@wordpress/plugins';
import { PluginBlockSettingsMenuItem } from '@wordpress/editor';

const PluginBlockSettingsMenuGroupTest = () => (
    <PluginBlockSettingsMenuItem
        allowedBlocks={ [ 'core/paragraph' ] }
        icon="smiley"
        label="Menu item text"
        onClick={ () => {
            alert( 'clicked' );
        } }
    />
);

registerPlugin( 'block-settings-menu-group-test', {
    render: PluginBlockSettingsMenuGroupTest,
} );
```

## Location
![Location](https://i0.wp.com/developer.wordpress.org/files/2026/06/plugin-block-settings-menu-item-screenshot.png?ssl=1 "PluginBlockSettingsMenuItem Location")
