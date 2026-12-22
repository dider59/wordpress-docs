---
title: "PluginPostPublishPanel"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/slotfills/plugin-post-publish-panel/"
order: 233
depth: 2
last_modified: "December 21, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/docs/reference-guides/slotfills/plugin-post-publish-panel.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/slotfills/plugin-more-menu-item/"
next: "https://developer.wordpress.org/block-editor/reference-guides/slotfills/plugin-post-status-info/"
---
# PluginPostPublishPanel

This slot allows for injecting items into the bottom of the post-publish panel that
appears after a post is published.

## Example
```javascript
import { registerPlugin } from '@wordpress/plugins';
import { PluginPostPublishPanel } from '@wordpress/editor';

const PluginPostPublishPanelTest = () => (
    <PluginPostPublishPanel>
        <p>Post Publish Panel</p>
    </PluginPostPublishPanel>
);

registerPlugin( 'post-publish-panel-test', {
    render: PluginPostPublishPanelTest,
} );
```

## Location
![post publish panel](https://i0.wp.com/developer.wordpress.org/files/2026/06/plugin-post-publish-panel.png?ssl=1)
