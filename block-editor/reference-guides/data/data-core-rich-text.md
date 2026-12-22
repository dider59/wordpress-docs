---
title: "Rich Text"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/data/data-core-rich-text/"
order: 528
depth: 2
last_modified: "December 21, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/docs/reference-guides/data/data-core-rich-text.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/data/data-core-reusable-blocks/"
next: "https://developer.wordpress.org/block-editor/reference-guides/data/data-core-viewport/"
---
# Rich Text

Namespace: `core/rich-text`.

## Selectors
### getFormatType
Returns a format type by name.

_Usage_

```javascript
import { __, sprintf } from '@wordpress/i18n';
import { store as richTextStore } from '@wordpress/rich-text';
import { useSelect } from '@wordpress/data';

const ExampleComponent = () => {
   const { getFormatType } = useSelect(
       ( select ) => select( richTextStore ),
       []
   );

   const boldFormat = getFormatType( 'core/bold' );

   return boldFormat ? (
       <ul>
           { Object.entries( boldFormat )?.map( ( [ key, value ] ) => (
               <li>
                   { key } : { value }
               </li>
          ) ) }
      </ul>
   ) : (
       __( 'Not Found' )
   ;
};
```

_Parameters_

 * _state_ `State`: Data state.
 * _name_ `string`: Format type name.

_Returns_

 * `FormatType | undefined`: Format type.

### getFormatTypeForBareElement
Gets the format type, if any, that can handle a bare element (without a data-format-type
attribute), given the tag name of this element.

_Usage_

```javascript
import { __, sprintf } from '@wordpress/i18n';
import { store as richTextStore } from '@wordpress/rich-text';
import { useSelect } from '@wordpress/data';

const ExampleComponent = () => {
    const { getFormatTypeForBareElement } = useSelect(
        ( select ) => select( richTextStore ),
        []
    );

    const format = getFormatTypeForBareElement( 'strong' );

    return format && <p>{ sprintf( __( 'Format name: %s' ), format.name ) }</p>;
};
```

_Parameters_

 * _state_ `State`: Data state.
 * _bareElementTagName_ `string`: The tag name of the element to find a format type
   for.

_Returns_

 * `FormatType | undefined`: Format type.

### getFormatTypeForClassName
Gets the format type, if any, that can handle an element, given its classes.

_Usage_

```javascript
import { __, sprintf } from '@wordpress/i18n';
import { store as richTextStore } from '@wordpress/rich-text';
import { useSelect } from '@wordpress/data';

const ExampleComponent = () => {
    const { getFormatTypeForClassName } = useSelect(
        ( select ) => select( richTextStore ),
        []
    );

    const format = getFormatTypeForClassName( 'has-inline-color' );

    return format && <p>{ sprintf( __( 'Format name: %s' ), format.name ) }</p>;
};
```

_Parameters_

 * _state_ `State`: Data state.
 * _elementClassName_ `string`: The classes of the element to find a format type
   for.

_Returns_

 * `FormatType | undefined`: Format type.

### getFormatTypes
Returns all the available format types.

_Usage_

```javascript
import { __, sprintf } from '@wordpress/i18n';
import { store as richTextStore } from '@wordpress/rich-text';
import { useSelect } from '@wordpress/data';

const ExampleComponent = () => {
    const { getFormatTypes } = useSelect(
        ( select ) => select( richTextStore ),
        []
    );

    const availableFormats = getFormatTypes();

    return availableFormats ? (
        <ul>
            { availableFormats?.map( ( format ) => (
                <li>{ format.name }</li>
            ) ) }
        </ul>
    ) : (
        __( 'No Formats available' )
    );
};
```

_Parameters_

 * _state_ `State`: Data state.

_Returns_

 * `FormatType[]`: Format types.

## Actions
Nothing to document.
