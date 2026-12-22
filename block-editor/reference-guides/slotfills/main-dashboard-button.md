---
title: "MainDashboardButton"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/slotfills/main-dashboard-button/"
order: 229
depth: 2
last_modified: "December 21, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/docs/reference-guides/slotfills/main-dashboard-button.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/slotfills/"
next: "https://developer.wordpress.org/block-editor/reference-guides/slotfills/plugin-block-settings-menu-item/"
---
# MainDashboardButton

This slot allows replacing the default main dashboard button in the post editor.
It is no longer available in the site editor as of WordPress 6.2.
 It’s used for returning back to main wp-admin dashboard when editor is in fullscreen
mode.

 Please note that this SlotFill is still considered experimental and may change

## Examples
### Change the icon
This will replace the W icon button in the header with a close icon.

```javascript
import { registerPlugin } from '@wordpress/plugins';
import { __experimentalMainDashboardButton as MainDashboardButton } from '@wordpress/edit-post';
import { close } from '@wordpress/icons';

const MainDashboardButtonTest = () => (
    <MainDashboardButton>
        <FullscreenModeClose icon={ close } />
    </MainDashboardButton>
);

registerPlugin( 'main-dashboard-button-test', {
    render: MainDashboardButtonTest,
} );
```

![The edit post screen in fullscreen mode displaying a close icon instead of the default W](https://i0.wp.com/developer.wordpress.org/files/2024/08/main-dashboard-button-close-icon-example.png?ssl=1 "Replace the W icon button in the header with a close icon")

### Change the icon and link
This example will change the icon in the header to indicate an external link that
will take the user to https://wordpress.org when clicked.

```javascript
import { registerPlugin } from '@wordpress/plugins';
import {
    __experimentalFullscreenModeClose as FullscreenModeClose,
    __experimentalMainDashboardButton as MainDashboardButton,
} from '@wordpress/edit-post';
import { external } from '@wordpress/icons';

const MainDashboardButtonIconTest = () => (
    <MainDashboardButton>
        <FullscreenModeClose icon={ external } href="https://wordpress.org" />
    </MainDashboardButton>
);

registerPlugin( 'main-dashboard-button-icon-test', {
    render: MainDashboardButtonIconTest,
} );
```

![The edit post screen in fullscreen mode displaying an external link icon instead of the default W](https://i0.wp.com/developer.wordpress.org/files/2024/08/main-dashboard-button-external-link-example.png?ssl=1 "Change the icon in the header to indicate an external link that will take the user to https://wordpress.org when clicked")
