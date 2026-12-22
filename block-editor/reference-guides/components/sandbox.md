---
title: "Sandbox"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/components/sandbox/"
order: 341
depth: 2
last_modified: "December 21, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/packages/components/src/sandbox/README.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/components/responsive-wrapper/"
next: "https://developer.wordpress.org/block-editor/reference-guides/components/scroll-lock/"
---
# Sandbox

This component provides an isolated environment for arbitrary HTML via iframes.

## Usage
```jsx
import { SandBox } from '@wordpress/components';

const MySandBox = () => (
    <SandBox html="<p>Content</p>" title="SandBox" type="embed" />
);
```

## Props
### html: string
The HTML to render in the body of the iframe document.

 * Required: No
 * Default: “”

### [onFocus: React.DOMAttributes< HTMLIFrameElement >[ ‘onFocus’ ]](https://developer.wordpress.org/block-editor/reference-guides/components/sandbox/?output_format=md#onfocus-react-domattributes-htmliframeelement-onfocus)

The `onFocus` callback for the iframe.

 * Required: No

### [scripts: string[]](https://developer.wordpress.org/block-editor/reference-guides/components/sandbox/?output_format=md#scripts-string)

An array of script URLs to inject as `<script>` tags into the bottom of the `<body>`
of the iframe document.

 * Required: No
 * Default: []

### [styles: string[]](https://developer.wordpress.org/block-editor/reference-guides/components/sandbox/?output_format=md#styles-string)

An array of CSS strings to inject into the `<head>` of the iframe document.

 * Required: No
 * Default: []

### title: string
The `<title>` of the iframe document.

 * Required: No
 * Default: “”

### type: string
The CSS class name to apply to the `<html>` and `<body>` elements of the iframe.

 * Required: No
 * Default: “”

### [tabIndex: HTMLElement[ ‘tabIndex’ ]](https://developer.wordpress.org/block-editor/reference-guides/components/sandbox/?output_format=md#tabindex-htmlelement-tabindex)

The `tabindex` the iframe should receive.

 * Required: No
