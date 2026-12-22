---
title: "CardHeader"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/components/card-header/"
order: 266
depth: 2
last_modified: "December 21, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/packages/components/src/card/card-header/README.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/components/date-range-calendar/"
next: "https://developer.wordpress.org/block-editor/reference-guides/components/card-media/"
---
# CardHeader

`CardHeader` renders an optional header within a [`Card`](https://developer.wordpress.org/block-editor/reference-guide/components/card/card/).

## Usage
```jsx
import { Card, CardHeader } from '@wordpress/components';

const Example = () => (
    <Card>
        <CardHeader>...</CardHeader>
        <CardBody>...</CardBody>
    </Card>
);
```

## Props
Note: This component is connected to [`Card`‘s Context](https://developer.wordpress.org/block-editor/reference-guide/components/card/card/#context).
The value of the `size` and `isBorderless` props is derived from the `Card` parent
component (if there is one). Setting these props directly on this component will
override any derived values.

### isBorderless: boolean
Renders without a border.

 * Required: No
 * Default: `false`

### isShady: boolean
Renders with a light gray background color.

 * Required: No
 * Default: `false`

### size: string | object
Determines the amount of padding within the component. Can be specified either as
a single size token or as an object.

 * Required: No
 * Default: `medium`
 * Allowed values:
 * Single size token: `none`, `xSmall`, `small`, `medium`, `large`
 * Object:
 * ```typescript
   {
     blockStart: 'none' |  'xSmall' | 'small' | 'medium' | 'large';
     blockEnd: 'none' | 'xSmall' | 'small' | 'medium' | 'large';
     inlineStart: 'none' | 'xSmall' | 'small' | 'medium' | 'large';
     inlineEnd: 'none' | 'xSmall' | 'small' | 'medium' | 'large';
   }
   ```
