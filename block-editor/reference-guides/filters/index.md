---
title: "Hooks Reference"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/filters/"
order: 209
depth: 1
last_modified: "December 21, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/docs/reference-guides/filters/README.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-widgets/core-block-tag-cloud/"
next: "https://developer.wordpress.org/block-editor/reference-guides/filters/block-filters/"
---
# Hooks Reference

[Hooks](../../../plugins/hooks/index.md) are a way for one piece
of code to interact/modify another piece of code. They provide one way for plugins
and themes to interact with the editor, but they’re also used extensively by WordPress
Core itself.

There are two types of hooks: [Actions](../../../plugins/hooks/actions.md)
and [Filters](../../../plugins/hooks/filters.md). In addition
to PHP actions and filters, WordPress also provides a mechanism for registering
and executing hooks in JavaScript. This functionality is also available on npm as
the [@wordpress/hooks](https://www.npmjs.com/package/@wordpress/hooks) package,
for general purpose use.

You can also learn more about both APIs: [PHP](https://developer.wordpress.org/reference/)
and [JavaScript](https://developer.wordpress.org/block-editor/reference-guide/packages/packages-hooks/).
