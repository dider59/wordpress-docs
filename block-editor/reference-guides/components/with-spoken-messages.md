---
title: "WithSpokenMessages"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/components/with-spoken-messages/"
order: 315
depth: 2
last_modified: "December 21, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/packages/components/src/higher-order/with-spoken-messages/README.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/components/with-notices/"
next: "https://developer.wordpress.org/block-editor/reference-guides/components/icon/"
---
# WithSpokenMessages

## Usage

```jsx
import { withSpokenMessages, Button } from '@wordpress/components';

const MyComponentWithSpokenMessages = withSpokenMessages(
    ( { speak, debouncedSpeak } ) => (
        <div>
            <Button
                variant="secondary"
                onClick={ () => speak( 'Spoken message' ) }
            >
                Speak
            </Button>
            <Button
                variant="secondary"
                onClick={ () => debouncedSpeak( 'Delayed message' ) }
            >
                Debounced Speak
            </Button>
        </div>
    )
);
```
