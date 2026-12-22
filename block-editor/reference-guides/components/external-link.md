---
title: "ExternalLink"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/components/external-link/"
order: 292
depth: 2
last_modified: "December 21, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/packages/components/src/external-link/README.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/components/elevation/"
next: "https://developer.wordpress.org/block-editor/reference-guides/components/flex-block/"
---
# ExternalLink

Link to an external resource.

## Usage
```jsx
import { ExternalLink } from '@wordpress/components';

const MyExternalLink = () => (
    <ExternalLink href="https://wordpress.org">WordPress.org</ExternalLink>
);
```

## Props
The component accepts the following props. Any other props will be passed through
to the `a`.

### children: ReactNode
The content to be displayed within the link.

 * Required: Yes

### href: string
The URL of the external resource.

 * Required: Yes
