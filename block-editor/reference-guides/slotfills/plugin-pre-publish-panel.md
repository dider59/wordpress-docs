---
title: "PluginPrePublishPanel"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/slotfills/plugin-pre-publish-panel/"
order: 235
depth: 2
last_modified: "December 21, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/docs/reference-guides/slotfills/plugin-pre-publish-panel.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/slotfills/plugin-post-status-info/"
next: "https://developer.wordpress.org/block-editor/reference-guides/slotfills/plugin-sidebar/"
---
# PluginPrePublishPanel

This slot allows for injecting items into the bottom of the pre-publish panel that
appears to confirm publishing after the user clicks “Publish”.

## Example
```javascript
import { registerPlugin } from '@wordpress/plugins';
import { PluginPrePublishPanel } from '@wordpress/editor';

const PluginPrePublishPanelTest = () => (
    <PluginPrePublishPanel>
        <p>Pre Publish Panel</p>
    </PluginPrePublishPanel>
);

registerPlugin( 'pre-publish-panel-test', {
    render: PluginPrePublishPanelTest,
} );
```

## Location
![Prepublish panel](https://i0.wp.com/developer.wordpress.org/files/2026/06/plugin-pre-publish-panel.png?ssl=1)
