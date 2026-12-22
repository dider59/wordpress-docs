---
title: "CardMedia"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/components/card-media/"
order: 267
depth: 2
last_modified: "December 21, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/packages/components/src/card/card-media/README.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/components/card-header/"
next: "https://developer.wordpress.org/block-editor/reference-guides/components/card/"
---
# CardMedia

`CardMedia` provides a container for full-bleed content within a [`Card`](https://developer.wordpress.org/block-editor/reference-guide/components/card/card/),
such as images, video, or even just a background color.

## Usage
```jsx
import { Card, CardBody, CardMedia } from '@wordpress/components';

const Example = () => (
    <Card>
        <CardMedia>
            <img src="..." />
        </CardMedia>
        <CardBody>...</CardBody>
    </Card>
);
```

## Placement
`CardMedia` can be placed in any order as a direct child of a `Card` (it can also
exist as the only child component). The styles will automatically round the corners
of the inner media element.
