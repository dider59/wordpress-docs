---
title: "@wordpress/boot"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/packages/packages-boot/"
order: 399
depth: 2
last_modified: "December 21, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/packages/boot/README.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/packages/packages-blocks/"
next: "https://developer.wordpress.org/block-editor/reference-guides/packages/packages-browserslist-config/"
---
# @wordpress/boot

Minimal boot package for WordPress admin pages.
 It renders a single-page React application into an admin screen
 and wires up its routes, menu items, and startup modules.

## Installation
Install the module

```bash
npm install @wordpress/boot --save
```

## Usage
The package exposes two entry points, one per admin page layout.
 A page’s generated PHP imports `@wordpress/boot` and calls the matching
 function with the page configuration.
 The pages themselves are declared through the [`@wordpress/build` pages configuration](https://github.com/WordPress/gutenberg/tree/HEAD/packages/wp-build/README.md).

### init
Boots a full-screen application that takes over the admin screen with its own sidebar
navigation. Used by pages generated in full-page mode (`page.php`).

```javascript
import { init } from '@wordpress/boot';

init( {
    mountId: 'my-page-app',
    menuItems,
    routes,
    initModules,
    dashboardLink,
} );
```

### initSinglePage
Boots an application embedded inside the standard wp-admin chrome, without the full-screen
sidebar. Used by pages generated in wp-admin mode (`page-wp-admin.php`).

```javascript
import { initSinglePage } from '@wordpress/boot';

initSinglePage( {
    mountId: 'my-page-app',
    routes,
    initModules,
} );
```

Both functions follow the same startup sequence:

 1. Register the page’s `menuItems` and `routes` in the store.
 2. Run the page’s init modules (see below).
 3. Render the application into `mountId`.

Boot’s internal shell is private. Consumers can style the mount element and
 their own route content. Boot does not provide stable styling hooks or
 replacement hooks for its internal layout, navigation, and surface elements.

## Init modules
Init modules are script modules that run a one-time setup step at page startup,
after menu items and routes are registered and before the app renders. They are
useful for tasks that cannot be expressed in the page’s static PHP configuration,
such as assigning menu-item icons or registering core-data entities.

Pass them as the `initModules` array. Each module must export an async `init` function:

```javascript
export async function init() {
    // One-time startup work.
}
```

Init modules are declared per page through the `wpPlugin.pages[].init` build configuration,
which loads them as static dependencies and forwards their IDs to `init` and `initSinglePage`.
See the [`@wordpress/build` init modules documentation](https://github.com/WordPress/gutenberg/tree/HEAD/packages/wp-build/README.md)
for the configuration details.

## Contributing to this package
This is an individual package that’s part of the Gutenberg project. The project
is organized as a monorepo. It’s made up of multiple self-contained software packages,
each with a specific purpose. The packages in this monorepo are published to [npm](https://www.npmjs.com/)
and used by [WordPress](https://make.wordpress.org/core/) as well as other software
projects.

To find out more about contributing to this package or Gutenberg as a whole, please
read the project’s main [contributor guide](https://github.com/WordPress/gutenberg/tree/HEAD/CONTRIBUTING.md).
