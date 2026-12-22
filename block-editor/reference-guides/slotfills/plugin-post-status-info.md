---
title: "PluginPostStatusInfo"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/slotfills/plugin-post-status-info/"
order: 234
depth: 2
last_modified: "December 21, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/docs/reference-guides/slotfills/plugin-post-status-info.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/slotfills/plugin-post-publish-panel/"
next: "https://developer.wordpress.org/block-editor/reference-guides/slotfills/plugin-pre-publish-panel/"
---
# PluginPostStatusInfo

This slots allows for the insertion of items in the Summary panel of the document
sidebar.

## Example
```javascript
import { registerPlugin } from '@wordpress/plugins';
import { PluginPostStatusInfo } from '@wordpress/editor';

const PluginPostStatusInfoTest = () => (
    <PluginPostStatusInfo>
        <p>Post Status Info SlotFill</p>
    </PluginPostStatusInfo>
);

registerPlugin( 'post-status-info-test', { render: PluginPostStatusInfoTest } );
```

## Location
![Location in the Summary panel](https://i0.wp.com/developer.wordpress.org/files/2026/06/plugin-post-status-info-location.png?ssl=1)
