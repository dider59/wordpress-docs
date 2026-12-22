---
title: "WithNotices"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/components/with-notices/"
order: 314
depth: 2
last_modified: "December 21, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/packages/components/src/higher-order/with-notices/README.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/components/with-focus-return/"
next: "https://developer.wordpress.org/block-editor/reference-guides/components/with-spoken-messages/"
---
# WithNotices

`withNotices` is a React [higher-order component](https://facebook.github.io/react/docs/higher-order-components.html)
used typically in adding the ability to post notice messages within the original
component.

Wrapping the original component with `withNotices` encapsulates the component with
the additional props `noticeOperations`, `noticeUI`, and `noticeList`.

**noticeOperations**
 Contains a number of useful functions to add notices to your site.

[#](with-notices.md#createNotice)
**createNotice**
 Function passed down as a prop that adds a new notice.

_Parameters_

 * _notice_ `object`: Notice to add.

[#](with-notices.md#createErrorNotice)
**createErrorNotice**
 Function passed as a prop that adds a new error notice.

_Parameters_

 * _msg_ `string`: Error message of the notice.

[#](with-notices.md#removeAllNotices)
**removeAllNotices**
 Function that removes all notices.

[#](with-notices.md#removeNotice)
**removeNotice**
 Function that removes notice by ID.

_Parameters_

 * _id_ `string`: ID of notice to remove.

[#](with-notices.md#noticeUi)**noticeUi**
 The rendered `NoticeList`.

[#](with-notices.md#noticeList)**noticeList**
 The array of notice objects to be displayed.

## Usage

```jsx
import { withNotices, Button } from '@wordpress/components';

const MyComponentWithNotices = withNotices(
    ( { noticeOperations, noticeUI } ) => {
        const addError = () =>
            noticeOperations.createErrorNotice( 'Error message' );
        return (
            <div>
                { noticeUI }
                <Button variant="secondary" onClick={ addError }>
                    Add error
                </Button>
            </div>
        );
    }
);
```
