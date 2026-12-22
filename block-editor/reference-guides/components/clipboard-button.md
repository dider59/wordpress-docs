---
title: "ClipboardButton"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/components/clipboard-button/"
order: 271
depth: 2
last_modified: "December 21, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/packages/components/src/clipboard-button/README.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/components/circular-option-picker/"
next: "https://developer.wordpress.org/block-editor/reference-guides/components/color-indicator/"
---
# ClipboardButton

This component is deprecated. Please use the `useCopyToClipboard` hook from the
`@wordpress/compose` package instead.

With a clipboard button, users copy text (or other elements) with a single click
or tap.

![Clipboard button component](https://i0.wp.com/wordpress.org/gutenberg/files/2019/07/clipboard-button-2-1.png?ssl=1)

## Usage
```jsx
import { useState } from 'react';
import { ClipboardButton } from '@wordpress/components';

const MyClipboardButton = () => {
    const [ hasCopied, setHasCopied ] = useState( false );
    return (
        <ClipboardButton
            variant="primary"
            text="Text to be copied."
            onCopy={ () => setHasCopied( true ) }
            onFinishCopy={ () => setHasCopied( false ) }
        >
            { hasCopied ? 'Copied!' : 'Copy Text' }
        </ClipboardButton>
    );
};
```

## Props
The component accepts the following props:

### className
The class that will be added to the classes of the underlying `<Button>` component.

 * Type: `string`
 * Required: no

### text
The text that will be copied to the clipboard.

 * Type: `string`
 * Required: yes

### onCopy
The function that will be called when the text is copied.

 * Type: `() => void`
 * Required: yes

### onFinishCopy
The function that will be called when the text is copied and the copy animation
is finished.

 * Type: `() => void`
 * Required: no

### Inherited props
Any additional props will be passed the underlying `<Button/>` component. See the
[Button](https://developer.wordpress.org/block-editor/reference-guide/components/button/#props)
component for more details on the available props.
