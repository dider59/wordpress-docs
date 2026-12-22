---
title: "CardDivider"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/components/card-divider/"
order: 262
depth: 2
last_modified: "December 21, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/packages/components/src/card/card-divider/README.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/components/card-body/"
next: "https://developer.wordpress.org/block-editor/reference-guides/components/date-calendar/"
---
# CardDivider

`CardDivider` renders an optional divider within a [`Card`](https://developer.wordpress.org/block-editor/reference-guide/components/card/card/).
It is typically used to divide multiple `CardBody` components from each other.

## Usage
```jsx
import { Card, CardBody, CardDivider } from '@wordpress/components';

const Example = () => (
    <Card>
        <CardBody>...</CardBody>
        <CardDivider />
        <CardBody>...</CardBody>
    </Card>
);
```

## Props
### Inherited props
`CardDivider` inherits all of the [`Divider` props](https://developer.wordpress.org/block-editor/reference-guide/components/divider/#props).
