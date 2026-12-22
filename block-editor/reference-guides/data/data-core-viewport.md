---
title: "The Viewport Data"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/data/data-core-viewport/"
order: 529
depth: 2
last_modified: "December 21, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/docs/reference-guides/data/data-core-viewport.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/data/data-core-rich-text/"
next: "https://developer.wordpress.org/block-editor/explanations/"
---
# The Viewport Data

Namespace: `core/viewport`.

## Selectors
### isViewportMatch
Returns true if the viewport matches the given query, or false otherwise.

_Usage_

```javascript
import { store as viewportStore } from '@wordpress/viewport';
import { useSelect } from '@wordpress/data';
import { __ } from '@wordpress/i18n';
const ExampleComponent = () => {
    const isMobile = useSelect(
        ( select ) => select( viewportStore ).isViewportMatch( '< small' ),
        []
    );

    return isMobile ? (
        <div>{ __( 'Mobile' ) }</div>
    ) : (
        <div>{ __( 'Not Mobile' ) }</div>
    );
};
```

_Parameters_

 * _state_ `ViewportState`: Viewport state object.
 * _query_ `ViewportQuery`: Query string. Includes operator and breakpoint name,
   space separated. Operator defaults to >=.

_Returns_

 * `boolean`: Whether viewport matches query.

## Actions
The actions in this package shouldn’t be used directly.

Nothing to document.
