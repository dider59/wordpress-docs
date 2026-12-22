---
title: "Customize Widgets"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/data/data-core-customize-widgets/"
order: 519
depth: 2
last_modified: "December 21, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/docs/reference-guides/data/data-core-customize-widgets.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/data/data-core-commands/"
next: "https://developer.wordpress.org/block-editor/reference-guides/data/data-core-edit-post/"
---
# Customize Widgets

Namespace: `core/customize-widgets`.

## Selectors
### isInserterOpened
Returns true if the inserter is opened.

_Usage_

```javascript
import { store as customizeWidgetsStore } from '@wordpress/customize-widgets';
import { __ } from '@wordpress/i18n';
import { useSelect } from '@wordpress/data';

const ExampleComponent = () => {
    const { isInserterOpened } = useSelect(
        ( select ) => select( customizeWidgetsStore ),
        []
    );

    return isInserterOpened()
        ? __( 'Inserter is open' )
        : __( 'Inserter is closed.' );
};
```

_Parameters_

 * _state_ `CustomizeWidgetsState`: Global application state.

_Returns_

 * `boolean`: Whether the inserter is opened.

## Actions
### setIsInserterOpened
Returns an action object used to open/close the inserter.

_Usage_

```javascript
import { useState } from 'react';
import { store as customizeWidgetsStore } from '@wordpress/customize-widgets';
import { __ } from '@wordpress/i18n';
import { useDispatch } from '@wordpress/data';
import { Button } from '@wordpress/components';

const ExampleComponent = () => {
    const { setIsInserterOpened } = useDispatch( customizeWidgetsStore );
    const [ isOpen, setIsOpen ] = useState( false );

    return (
        <Button
            onClick={ () => {
                setIsInserterOpened( ! isOpen );
                setIsOpen( ! isOpen );
            } }
        >
            { __( 'Open/close inserter' ) }
        </Button>
    );
};
```

_Parameters_

 * _value_ `boolean | InsertionPoint`: Whether the inserter should be opened (true)
   or closed (false). To specify an insertion point, use an object.
 * _value.rootClientId_ `string`: The root client ID to insert at.
 * _value.insertionIndex_ `number`: The index to insert at.

_Returns_

 * Action object.
