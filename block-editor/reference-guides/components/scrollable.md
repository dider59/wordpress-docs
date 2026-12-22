---
title: "Scrollable"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/components/scrollable/"
order: 343
depth: 2
last_modified: "December 21, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/packages/components/src/scrollable/README.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/components/scroll-lock/"
next: "https://developer.wordpress.org/block-editor/reference-guides/components/search-control/"
---
# Scrollable

This component is deprecated. Write your own CSS instead.

`Scrollable` is a layout component that puts content in a scrollable container.

## Usage
```jsx
import { __experimentalScrollable as Scrollable } from '@wordpress/components';

function Example() {
    return (
        <Scrollable style={ { maxHeight: 200 } }>
            <div style={ { height: 500 } }>...</div>
        </Scrollable>
    );
}
```

## Props
### children: ReactNode
The children elements.

 * Required: Yes

### scrollDirection: string
Renders a scrollbar for a specific axis when content overflows.

 * Required: No
 * Default: `y`
 * Allowed values: `x`, `y`, `auto`

### smoothScroll: boolean
Enables (CSS) smooth scrolling.

 * Required: No
 * Default: `false`
