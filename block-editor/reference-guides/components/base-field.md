---
title: "BaseField"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/components/base-field/"
order: 247
depth: 2
last_modified: "February 9, 2023"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/packages/components/src/base-field/README.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/components/"
next: "https://developer.wordpress.org/block-editor/reference-guides/components/flyout/"
---
# BaseField

 This feature is still experimental. “Experimental” means this is an early implementation
subject to drastic and breaking changes.

`BaseField` is an internal (i.e., not exported in the `index.js`) primitive component
used for building more complex fields like `TextField`. It provides error handling
and focus styles for field components. It does _not_ handle layout of the component
aside from wrapping the field in a `Flex` wrapper.

## Usage
`BaseField` is primarily used as a hook rather than a component:

```javascript
function useExampleField( props ) {
    const { as = 'input', ...baseProps } = useBaseField( props );

    const inputProps = {
        as,
        // more cool stuff here
    };

    return { inputProps, ...baseProps };
}

function ExampleField( props, forwardRef ) {
    const { preFix, affix, disabled, inputProps, ...baseProps } =
        useExampleField( props );

    return (
        <View { ...baseProps } disabled={ disabled }>
            { preFix }
            <View autocomplete="off" { ...inputProps } disabled={ disabled } />
            { affix }
        </View>
    );
}
```

## Props
### disabled: boolean
Whether the field is disabled.

 * Required: No

### hasError: boolean
Renders an error style around the component.

 * Required: No
 * Default: `false`

### isInline: boolean
Renders a component that can be inlined in some text.

 * Required: No
 * Default: `false`

### isSubtle: boolean
Renders a subtle variant of the component.

 * Required: No
 * Default: `false`
