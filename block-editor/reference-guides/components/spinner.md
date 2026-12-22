---
title: "Spinner"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/components/spinner/"
order: 349
depth: 2
last_modified: "December 21, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/packages/components/src/spinner/README.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/components/spacer/"
next: "https://developer.wordpress.org/block-editor/reference-guides/components/surface/"
---
# Spinner

`Spinner` is a component used to notify users that their action is being processed.

## Usage
```jsx
import { Spinner } from '@wordpress/components';

function Example() {
    return <Spinner />;
}
```

## Best practices
The spinner component should:

 * Signal to users that the processing of their request is underway and will soon
   complete.

Check out the [Storybook page](https://wordpress.github.io/gutenberg/?path=/docs/components-spinner--docs)
for a visual exploration of this component.
