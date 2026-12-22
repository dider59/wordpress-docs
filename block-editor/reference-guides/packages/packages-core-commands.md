---
title: "@wordpress/core-commands"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/packages/packages-core-commands/"
order: 406
depth: 2
last_modified: "December 21, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/packages/core-commands/README.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/packages/packages-core-abilities/"
next: "https://developer.wordpress.org/block-editor/reference-guides/packages/packages-core-data/"
---
# @wordpress/core-commands

This package includes a list of reusable WordPress Admin commands. These commands
can be used in multiple WP Admin pages.

## Installation
Install the module

```bash
npm install @wordpress/core-commands --save
```

_This package assumes that your code will run in an **ES2015+** environment. If
you’re using an environment that has limited or no support for such language features
and APIs, you should include [the polyfill shipped in `@wordpress/babel-preset-default`](https://github.com/WordPress/gutenberg/tree/HEAD/packages/babel-preset-default#polyfill)
in your code._

## API
### AdminMenuCommand
Undocumented declaration.

### CommandPaletteSettings
Undocumented declaration.

### initializeCommandPalette
Initializes the Command Palette.

_Parameters_

 * _settings_ `CommandPaletteSettings`: Command palette settings.

### privateApis
Undocumented declaration.

## Contributing to this package
This is an individual package that’s part of the Gutenberg project. The project
is organized as a monorepo. It’s made up of multiple self-contained software packages,
each with a specific purpose. The packages in this monorepo are published to [npm](https://www.npmjs.com/)
and used by [WordPress](https://make.wordpress.org/core/) as well as other software
projects.

To find out more about contributing to this package or Gutenberg as a whole, please
read the project’s main [contributor guide](https://github.com/WordPress/gutenberg/tree/HEAD/CONTRIBUTING.md).
