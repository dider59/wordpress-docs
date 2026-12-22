---
title: "@wordpress/dom-ready"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/packages/packages-dom-ready/"
order: 422
depth: 2
last_modified: "December 21, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/packages/dom-ready/README.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/packages/packages-docgen/"
next: "https://developer.wordpress.org/block-editor/reference-guides/packages/packages-dom/"
---
# @wordpress/dom-ready

Execute callback after the DOM is loaded.

## Installation
Install the module

```bash
npm install @wordpress/dom-ready --save
```

_This package assumes that your code will run in an **ES2015+** environment. If
you’re using an environment that has limited or no support for such language features
and APIs, you should include [the polyfill shipped in `@wordpress/babel-preset-default`](https://github.com/WordPress/gutenberg/tree/HEAD/packages/babel-preset-default#polyfill)
in your code._

## API
### default
Specify a function to execute when the DOM is fully loaded.

_Usage_

```javascript
import domReady from '@wordpress/dom-ready';

domReady( function () {
    //do something after DOM loads.
} );
```

_Parameters_

 * _callback_ `VoidFunction`: A function to execute after the DOM is ready.

## Browser support
See [https://make.wordpress.org/core/handbook/best-practices/browser-support/](https://make.wordpress.org/core/handbook/best-practices/browser-support/)

## Contributing to this package
This is an individual package that’s part of the Gutenberg project. The project
is organized as a monorepo. It’s made up of multiple self-contained software packages,
each with a specific purpose. The packages in this monorepo are published to [npm](https://www.npmjs.com/)
and used by [WordPress](https://make.wordpress.org/core/) as well as other software
projects.

To find out more about contributing to this package or Gutenberg as a whole, please
read the project’s main [contributor guide](https://github.com/WordPress/gutenberg/tree/HEAD/CONTRIBUTING.md).
