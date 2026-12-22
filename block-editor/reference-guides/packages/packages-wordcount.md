---
title: "@wordpress/wordcount"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/packages/packages-wordcount/"
order: 508
depth: 2
last_modified: "December 21, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/packages/wordcount/README.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/packages/packages-widgets/"
next: "https://developer.wordpress.org/block-editor/reference-guides/packages/packages-worker-threads/"
---
# @wordpress/wordcount

WordPress word count utility.

## Installation
Install the module

```bash
npm install @wordpress/wordcount --save
```

_This package assumes that your code will run in an **ES2015+** environment. If
you’re using an environment that has limited or no support for such language features
and APIs, you should include [the polyfill shipped in `@wordpress/babel-preset-default`](https://github.com/WordPress/gutenberg/tree/HEAD/packages/babel-preset-default#polyfill)
in your code._

## API
### count
Count some words.

_Usage_

```typescript
import { count } from '@wordpress/wordcount';
const numberOfWords = count( 'Words to count', 'words', {} );
```

_Parameters_

 * _text_ `string`: The text being processed
 * _type_ `Strategy`: The type of count. Accepts ‘words’, ‘characters_excluding_spaces’,
   or ‘characters_including_spaces’.
 * _userSettings_ `UserSettings`: Custom settings object.

_Returns_

 * `number`: The word or character count.

## Contributing to this package
This is an individual package that’s part of the Gutenberg project. The project
is organized as a monorepo. It’s made up of multiple self-contained software packages,
each with a specific purpose. The packages in this monorepo are published to [npm](https://www.npmjs.com/)
and used by [WordPress](https://make.wordpress.org/core/) as well as other software
projects.

To find out more about contributing to this package or Gutenberg as a whole, please
read the project’s main [contributor guide](https://github.com/WordPress/gutenberg/tree/HEAD/CONTRIBUTING.md).
