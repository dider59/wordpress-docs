---
title: "WithFallbackStyles"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/components/with-fallback-styles/"
order: 310
depth: 2
last_modified: "December 21, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/packages/components/src/higher-order/with-fallback-styles/README.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/components/with-constrained-tabbing/"
next: "https://developer.wordpress.org/block-editor/reference-guides/components/with-filters/"
---
# WithFallbackStyles

## Usage

```jsx
import { withFallbackStyles, Button } from '@wordpress/components';

const { getComputedStyle } = window;

const MyComponentWithFallbackStyles = withFallbackStyles(
    ( node, ownProps ) => {
        const buttonNode = node.querySelector( 'button' );
        return {
            fallbackBackgroundColor: getComputedStyle( buttonNode )
                .backgroundColor,
            fallbackTextColor: getComputedStyle( buttonNode ).color,
        };
    }
)( ( { fallbackTextColor, fallbackBackgroundColor } ) => (
    <div>
        <Button variant="primary">My button</Button>
        <div>Text color: { fallbackTextColor }</div>
        <div>Background color: { fallbackBackgroundColor }</div>
    </div>
) );
```
