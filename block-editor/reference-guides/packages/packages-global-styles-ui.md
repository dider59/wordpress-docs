---
title: "@wordpress/global-styles-ui"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/packages/packages-global-styles-ui/"
order: 437
depth: 2
last_modified: "December 21, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/packages/global-styles-ui/README.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/packages/packages-global-styles-engine/"
next: "https://developer.wordpress.org/block-editor/reference-guides/packages/packages-grid/"
---
# @wordpress/global-styles-ui

UI components for managing WordPress Global Styles.

## Installation
Install the module:

```bash
npm install @wordpress/global-styles-ui --save
```

## Usage
```javascript
import { GlobalStylesUI } from '@wordpress/global-styles-ui';

function MyComponent() {
    return (
        <GlobalStylesUI
            value={ userStyles }
            baseValue={ themeStyles }
            onChange={ handleChange }
        />
    );
}
```

## API
### GlobalStylesUI
Main component for the Global Styles editor interface.

**Props:**

 * `value` (GlobalStylesConfig): User’s custom global styles
 * `baseValue` (GlobalStylesConfig): Theme’s default global styles
 * `onChange` (Function): Callback when styles change
 * `path` (string, optional): Current navigation path
 * `onPathChange` (Function, optional): Callback when path changes
 * `fontLibraryEnabled` (boolean, optional): Enable font library features
 * `serverCSS` (array, optional): Server CSS styles
 * `serverSettings` (object, optional): Server settings

## Contributing
See [CONTRIBUTING.md](https://developer.wordpress.org/block-editor/reference-guides/packages/packages-global-styles-ui/../../CONTRIBUTING.md)
for details.
