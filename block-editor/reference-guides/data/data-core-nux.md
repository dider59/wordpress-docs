---
title: "The NUX (New User Experience) Data"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/data/data-core-nux/"
order: 512
depth: 2
last_modified: "May 22, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/docs/reference-guides/data/data-core-nux.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/data/"
next: "https://developer.wordpress.org/block-editor/reference-guides/data/data-core/"
---
# The NUX (New User Experience) Data

Namespace: `core/nux`.

## Selectors
### areTipsEnabled
Returns whether or not tips are globally enabled.

_Parameters_

 * _state_ `Object`: Global application state.

_Returns_

 * `boolean`: Whether tips are globally enabled.

### getAssociatedGuide
Returns an object describing the guide, if any, that the given tip is a part of.

_Parameters_

 * _state_ `Object`: Global application state.
 * _tipId_ `string`: The tip to query.

_Returns_

 * `?NUXGuideInfo`: Information about the associated guide.

### isTipVisible
Determines whether or not the given tip is showing. Tips are hidden if they are
disabled, have been dismissed, or are not the current tip in any guide that they
have been added to.

_Parameters_

 * _state_ `Object`: Global application state.
 * _tipId_ `string`: The tip to query.

_Returns_

 * `boolean`: Whether or not the given tip is showing.

## Actions
### disableTips
Returns an action object that, when dispatched, prevents all tips from showing again.

_Returns_

 * `Object`: Action object.

### dismissTip
Returns an action object that, when dispatched, dismisses the given tip. A dismissed
tip will not show again.

_Parameters_

 * _id_ `string`: The tip to dismiss.

_Returns_

 * `Object`: Action object.

### enableTips
Returns an action object that, when dispatched, makes all tips show again.

_Returns_

 * `Object`: Action object.

### triggerGuide
Returns an action object that, when dispatched, presents a guide that takes the
user through a series of tips step by step.

_Parameters_

 * _tipIds_ `string[]`: Which tips to show in the guide.

_Returns_

 * `Object`: Action object.
