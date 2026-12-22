---
title: "The Commands Data"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/data/data-core-commands/"
order: 518
depth: 2
last_modified: "December 21, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/docs/reference-guides/data/data-core-commands.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/data/data-core-blocks/"
next: "https://developer.wordpress.org/block-editor/reference-guides/data/data-core-customize-widgets/"
---
# The Commands Data

Namespace: `core/commands`.

## Selectors
### getCommandLoaders
Returns the registered command loaders.

_Parameters_

 * _state_ `State`: State tree.
 * _contextual_ `boolean`: Whether to return only contextual command loaders.

_Returns_

 * The list of registered command loaders.

### getCommands
Returns the registered static commands.

_Parameters_

 * _state_ `State`: State tree.
 * _contextual_ `boolean`: Whether to return only contextual commands.

_Returns_

 * The list of registered commands.

### getContext
Returns whether the active context.

_Parameters_

 * _state_ `State`: State tree.

_Returns_

 * Context.

### isOpen
Returns whether the command palette is open.

_Parameters_

 * _state_ `State`: State tree.

_Returns_

 * Returns whether the command palette is open.

## Actions
### close
Closes the command palette.

_Returns_

 * action.

### open
Opens the command palette.

_Returns_

 * action.

### registerCommand
Returns an action object used to register a new command.

_Parameters_

 * _config_ `CommandConfig`: Command config.

_Returns_

 * action.

### registerCommandLoader
Register command loader.

_Parameters_

 * _config_ `CommandLoaderConfig`: Command loader config.

_Returns_

 * action.

### unregisterCommand
Returns an action object used to unregister a command.

_Parameters_

 * _name_ `string`: Command name.

_Returns_

 * action.

### unregisterCommandLoader
Unregister command loader hook.

_Parameters_

 * _name_ `string`: Command loader name.

_Returns_

 * action.
