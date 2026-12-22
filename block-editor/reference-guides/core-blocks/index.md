---
title: "Core Blocks Reference"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/"
order: 77
depth: 1
last_modified: "December 22, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/docs/reference-guides/core-blocks/README.md"
prev: "https://developer.wordpress.org/block-editor/reference-guides/block-api/block-variations/"
next: "https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-design/"
---
# Core Blocks Reference

This page lists the blocks included in the block-library package.

 * Items marked with a strikeout (~~strikeout~~) are explicitly disabled.
 * Blocks marked with **Experimental:** pluginOnly are only available when Gutenberg
   is active.
 * Blocks marked with **Experimental:** true are only available when Gutenberg is
   active and the “Experimental blocks” setting is enabled on the Gutenberg > Experiments
   page.

 **Deprecated blocks** — the following blocks are deprecated and should not be used
in new content.

 * [Comment Author Avatar (deprecated)](core-blocks-theme/core-block-comment-author-avatar.md)
   (`core/comment-author-avatar`) — Please use the Avatar block instead.
 * [Author (deprecated)](core-blocks-theme/core-block-post-author.md)
   (`core/post-author`) — Please use the Avatar block, the Author Name block, and
   the Author Biography block instead.
 * [Comment (deprecated)](core-blocks-theme/core-block-post-comment.md)
   (`core/post-comment`) — Please use the Comments block instead.
 * [Text Columns (deprecated)](core-blocks-design/core-block-text-columns.md)
   (`core/text-columns`) — Please use the Columns block instead.

## Accordion
Display a foldable layout that groups content in collapsible sections.

 * **Name:** [core/accordion](core-blocks-design/core-block-accordion.md)
 * **Category:** [design](core-blocks-design/index.md)
 * **Allowed Blocks:** core/accordion-item
 * **Supports:** align (full, wide), anchor, ariaLabel, background (backgroundImage,
   backgroundSize, gradient), color (background, button, gradients, heading, link,
   text), contentRole, interactivity, layout, listView, shadow, spacing (blockGap,
   margin, padding), typography (fontSize, lineHeight), ~~html~~
 * **Attributes:** autoclose, headingLevel, iconPosition, levelOptions, showIcon

## Accordion Heading
Display a heading that toggles the accordion panel.

 * **Name:** [core/accordion-heading](core-blocks-design/core-block-accordion-heading.md)
 * **Category:** [design](core-blocks-design/index.md)
 * **Parent:** core/accordion-item
 * **Supports:** anchor, background (gradient), color (background, gradients, text),
   interactivity, shadow, spacing (padding), typography (fontSize, lineHeight),
   ~~align~~, ~~lock~~, ~~visibility~~
 * **Attributes:** iconPosition, level, openByDefault, showIcon, title

## Accordion Item
Wrap the heading and panel in one unit.

 * **Name:** [core/accordion-item](core-blocks-design/core-block-accordion-item.md)
 * **Category:** [design](core-blocks-design/index.md)
 * **Parent:** core/accordion
 * **Allowed Blocks:** core/accordion-heading, core/accordion-panel
 * **Supports:** background (gradient), color (background, button, gradients, heading,
   link, text), contentRole, interactivity, layout (~~allowEditing~~), shadow, spacing
   (blockGap, margin, padding), typography (fontSize, lineHeight), ~~html~~
 * **Attributes:** openByDefault

## Accordion Panel
Contain the hidden or revealed content beneath the heading.

 * **Name:** [core/accordion-panel](core-blocks-design/core-block-accordion-panel.md)
 * **Category:** [design](core-blocks-design/index.md)
 * **Parent:** core/accordion-item
 * **Supports:** allowedBlocks, background (backgroundImage, backgroundSize, gradient),
   color (background, button, gradients, heading, link, text), contentRole, interactivity,
   layout (~~allowEditing~~), shadow, spacing (blockGap, padding), typography (fontSize,
   lineHeight), ~~html~~, ~~lock~~, ~~visibility~~
 * **Attributes:** templateLock

## Archives
Display a date archive of your posts.

 * **Name:** [core/archives](core-blocks-widgets/core-block-archives.md)
 * **Category:** [widgets](core-blocks-widgets/index.md)
 * **Supports:** align, anchor, background (backgroundImage, backgroundSize, gradient),
   color (background, gradients, link, text), dimensions (minHeight), interactivity
   (clientNavigation), spacing (margin, padding), typography (fontSize, lineHeight),
   ~~html~~
 * **Attributes:** displayAsDropdown, showLabel, showPostCounts, type

## Audio
Embed a simple audio player.

 * **Name:** [core/audio](core-blocks-media/core-block-audio.md)
 * **Category:** [media](core-blocks-media/index.md)
 * **Supports:** align, anchor, color (link, ~~background~~, ~~text~~), interactivity
   (clientNavigation), spacing (margin, padding)
 * **Attributes:** autoplay, blob, caption, id, loop, preload, src

## Avatar
Add a user’s avatar.

 * **Name:** [core/avatar](core-blocks-theme/core-block-avatar.md)
 * **Category:** [theme](core-blocks-theme/index.md)
 * **Supports:** align, anchor, color (~~background~~, ~~text~~), filter (duotone),
   interactivity (clientNavigation), shadow, spacing (margin, padding), ~~alignWide~~,
   ~~html~~
 * **Attributes:** isLink, linkTarget, size, userId

## Pattern
Reuse this design across your site.

 * **Name:** [core/block](core-blocks-reusable/core-block-block.md)
 * **Category:** [reusable](core-blocks-reusable/index.md)
 * **Supports:** interactivity (clientNavigation), ~~customCSS~~, ~~customClassName~~,
   ~~html~~, ~~inserter~~, ~~renaming~~, ~~visibility~~
 * **Attributes:** content, ref

## Breadcrumbs
Display a breadcrumb trail showing the path to the current page.

 * **Name:** [core/breadcrumbs](core-blocks-theme/core-block-breadcrumbs.md)
 * **Category:** [theme](core-blocks-theme/index.md)
 * **Supports:** align (full, wide), anchor, background (gradient), color (background,
   gradients, link, text), interactivity (clientNavigation), spacing (margin, padding),
   typography (fontSize, lineHeight), ~~html~~
 * **Attributes:** prefersTaxonomy, separator, showCurrentItem, showHomeItem, showOnHomePage

## Button
Prompt visitors to take action with a button-style link.

 * **Name:** [core/button](core-blocks-design/core-block-button.md)
 * **Category:** [design](core-blocks-design/index.md)
 * **Parent:** core/buttons
 * **Supports:** anchor, background (backgroundImage, backgroundSize, gradient),
   color (background, gradients, text), dimensions (width), interactivity (clientNavigation),
   shadow, spacing (padding), splitting, typography (fontSize, lineHeight, textAlign),
   ~~alignWide~~, ~~align~~, ~~reusable~~
 * **Attributes:** backgroundColor, gradient, linkTarget, placeholder, rel, tagName,
   text, textColor, title, type, url

## Buttons
Prompt visitors to take action with a group of button-style links.

 * **Name:** [core/buttons](core-blocks-design/core-block-buttons.md)
 * **Category:** [design](core-blocks-design/index.md)
 * **Allowed Blocks:** core/button
 * **Supports:** align (full, wide), anchor, background (backgroundImage, backgroundSize,
   gradient), color (background, gradients, ~~text~~), contentRole, dimensions (minHeight,
   minWidth), interactivity (clientNavigation), layout (default, ~~allowInheriting~~,
   ~~allowSwitching~~), listView, shadow, spacing (blockGap, margin, padding), typography
   (fontSize, lineHeight), ~~html~~

## Calendar
A calendar of your site’s posts.

 * **Name:** [core/calendar](core-blocks-widgets/core-block-calendar.md)
 * **Category:** [widgets](core-blocks-widgets/index.md)
 * **Supports:** align, anchor, color (background, link, text), interactivity (clientNavigation),
   typography (fontSize, lineHeight), ~~html~~
 * **Attributes:** month, year

## Terms List
Display a list of all terms of a given taxonomy.

 * **Name:** [core/categories](core-blocks-widgets/core-block-categories.md)
 * **Category:** [widgets](core-blocks-widgets/index.md)
 * **Supports:** align, anchor, background (backgroundImage, backgroundSize, gradient),
   color (background, gradients, link, text), interactivity (clientNavigation),
   shadow, spacing (margin, padding), typography (fontSize, lineHeight, textColumns),
   ~~html~~
 * **Attributes:** displayAsDropdown, label, showEmpty, showHierarchy, showLabel,
   showOnlyTopLevel, showPostCounts, taxonomy

## Code
Display code snippets that respect your spacing and tabs.

 * **Name:** [core/code](core-blocks-text/core-block-code.md)
 * **Category:** [text](core-blocks-text/index.md)
 * **Supports:** align (wide), anchor, background (backgroundImage, backgroundSize,
   gradient), color (background, gradients, text), dimensions (minHeight, minWidth),
   interactivity (clientNavigation), shadow, spacing (margin, padding), typography
   (fontSize, lineHeight)
 * **Attributes:** content

## Column
A single column within a columns block.

 * **Name:** [core/column](core-blocks-design/core-block-column.md)
 * **Category:** [design](core-blocks-design/index.md)
 * **Parent:** core/columns
 * **Supports:** allowedBlocks, anchor, background (backgroundImage, backgroundSize,
   gradient), color (background, button, gradients, heading, link, text), interactivity
   (clientNavigation), layout, shadow, spacing (blockGap, padding), typography (fontSize,
   lineHeight), ~~html~~, ~~reusable~~
 * **Attributes:** templateLock, verticalAlignment, width

## Columns
Display content in multiple columns, with blocks added to each column.

 * **Name:** [core/columns](core-blocks-design/core-block-columns.md)
 * **Category:** [design](core-blocks-design/index.md)
 * **Allowed Blocks:** core/column
 * **Supports:** align (full, wide), anchor, background (backgroundImage, backgroundSize,
   gradient), color (background, button, gradients, heading, link, text), dimensions
   (minHeight, minWidth), interactivity (clientNavigation), layout (default, ~~allowEditing~~,
   ~~allowInheriting~~, ~~allowSwitching~~), shadow, spacing (blockGap, margin,
   padding), typography (fontSize, lineHeight), ~~html~~
 * **Attributes:** isStackedOnMobile, templateLock, verticalAlignment

## Comment Author Avatar (deprecated)
This block is deprecated. Please use the Avatar block instead.

 * **Name:** [core/comment-author-avatar](core-blocks-theme/core-block-comment-author-avatar.md)
 * **Experimental:** pluginOnly
 * **Category:** [theme](core-blocks-theme/index.md)
 * **Ancestor:** core/comment-template
 * **Supports:** color (background, ~~text~~), interactivity (clientNavigation),
   spacing (margin, padding), ~~html~~, ~~inserter~~
 * **Attributes:** height, width

## Comment Author Name
Display the name of the author of the comment.

 * **Name:** [core/comment-author-name](core-blocks-theme/core-block-comment-author-name.md)
 * **Category:** [theme](core-blocks-theme/index.md)
 * **Ancestor:** core/comment-template
 * **Supports:** anchor, background (gradient), color (background, gradients, link,
   text), interactivity (clientNavigation), spacing (margin, padding), typography
   (fontSize, lineHeight, textAlign), ~~html~~
 * **Attributes:** isLink, linkTarget

## Comment Content
Display the contents of a comment.

 * **Name:** [core/comment-content](core-blocks-theme/core-block-comment-content.md)
 * **Category:** [theme](core-blocks-theme/index.md)
 * **Ancestor:** core/comment-template
 * **Supports:** anchor, background (gradient), color (background, button, gradients,
   heading, link, text), spacing (padding), typography (fontSize, lineHeight, textAlign),
   ~~html~~

## Comment Date
Display the date on which the comment was posted.

 * **Name:** [core/comment-date](core-blocks-theme/core-block-comment-date.md)
 * **Category:** [theme](core-blocks-theme/index.md)
 * **Ancestor:** core/comment-template
 * **Supports:** anchor, background (gradient), color (background, gradients, link,
   text), interactivity (clientNavigation), spacing (margin, padding), typography
   (fontSize, lineHeight, textAlign), ~~html~~
 * **Attributes:** format, isLink

## Comment Edit Link
Display a link to edit the comment in the WordPress Dashboard. This link is only
visible to users with the edit comment capability.

 * **Name:** [core/comment-edit-link](core-blocks-theme/core-block-comment-edit-link.md)
 * **Category:** [theme](core-blocks-theme/index.md)
 * **Ancestor:** core/comment-template
 * **Supports:** anchor, background (gradient), color (background, gradients, link,
   ~~text~~), interactivity (clientNavigation), spacing (margin, padding), typography
   (fontSize, lineHeight, textAlign), ~~html~~
 * **Attributes:** linkTarget

## Comment Reply Link
Display a link to reply to a comment.

 * **Name:** [core/comment-reply-link](core-blocks-theme/core-block-comment-reply-link.md)
 * **Category:** [theme](core-blocks-theme/index.md)
 * **Ancestor:** core/comment-template
 * **Supports:** anchor, background (gradient), color (background, gradients, link,
   ~~text~~), spacing (margin, padding), typography (fontSize, lineHeight, textAlign),
   ~~html~~

## Comment Template
Contain the block elements used to display a comment, like the title, date, author,
avatar and more.

 * **Name:** [core/comment-template](core-blocks-design/core-block-comment-template.md)
 * **Category:** [design](core-blocks-design/index.md)
 * **Parent:** core/comments
 * **Supports:** align, anchor, interactivity (clientNavigation), spacing (margin,
   padding), typography (fontSize, lineHeight), ~~html~~, ~~reusable~~

## Comments
An advanced block that allows displaying post comments using different visual configurations.

 * **Name:** [core/comments](core-blocks-theme/core-block-comments.md)
 * **Category:** [theme](core-blocks-theme/index.md)
 * **Supports:** align (full, wide), anchor, background (backgroundImage, backgroundSize,
   gradient), color (background, button, gradients, heading, link, text), spacing
   (margin, padding), typography (fontSize, lineHeight), ~~html~~
 * **Attributes:** legacy, tagName

## Comments Pagination
Display a paginated navigation to next/previous set of comments, when applicable.

 * **Name:** [core/comments-pagination](core-blocks-theme/core-block-comments-pagination.md)
 * **Category:** [theme](core-blocks-theme/index.md)
 * **Parent:** core/comments
 * **Allowed Blocks:** core/comments-pagination-previous, core/comments-pagination-numbers,
   core/comments-pagination-next
 * **Supports:** align, anchor, background (gradient), color (background, gradients,
   link, text), interactivity (clientNavigation), layout (default, ~~allowInheriting~~,
   ~~allowSwitching~~), spacing (blockGap, margin, padding), typography (fontSize,
   lineHeight), ~~html~~, ~~reusable~~
 * **Attributes:** paginationArrow

## Comments Next Page
Display the next comment’s page link.

 * **Name:** [core/comments-pagination-next](core-blocks-theme/core-block-comments-pagination-next.md)
 * **Category:** [theme](core-blocks-theme/index.md)
 * **Parent:** core/comments-pagination
 * **Supports:** anchor, background (gradient), color (background, gradients, ~~text~~),
   interactivity (clientNavigation), spacing (padding), typography (fontSize, lineHeight),
   ~~html~~, ~~reusable~~
 * **Attributes:** label

## Comments Page Numbers
Display a list of page numbers for comments pagination.

 * **Name:** [core/comments-pagination-numbers](core-blocks-theme/core-block-comments-pagination-numbers.md)
 * **Category:** [theme](core-blocks-theme/index.md)
 * **Parent:** core/comments-pagination
 * **Supports:** anchor, background (gradient), color (background, gradients, ~~text~~),
   interactivity (clientNavigation), spacing (margin, padding), typography (fontSize,
   lineHeight), ~~html~~, ~~reusable~~

## Comments Previous Page
Display the previous comment’s page link.

 * **Name:** [core/comments-pagination-previous](core-blocks-theme/core-block-comments-pagination-previous.md)
 * **Category:** [theme](core-blocks-theme/index.md)
 * **Parent:** core/comments-pagination
 * **Supports:** anchor, background (gradient), color (background, gradients, ~~text~~),
   interactivity (clientNavigation), spacing (padding), typography (fontSize, lineHeight),
   ~~html~~, ~~reusable~~
 * **Attributes:** label

## Comments Title
Display a title with the number of comments.

 * **Name:** [core/comments-title](core-blocks-theme/core-block-comments-title.md)
 * **Category:** [theme](core-blocks-theme/index.md)
 * **Ancestor:** core/comments
 * **Supports:** align, anchor, background (gradient), color (background, gradients,
   text), interactivity (clientNavigation), spacing (margin, padding), typography
   (fontSize, lineHeight, textAlign), ~~html~~
 * **Attributes:** level, levelOptions, showCommentsCount, showPostTitle

## Cover
Add an image or video with a text overlay.

 * **Name:** [core/cover](core-blocks-media/core-block-cover.md)
 * **Category:** [media](core-blocks-media/index.md)
 * **Supports:** align, allowedBlocks, anchor, color (button, heading, link, text,
   ~~background~~, ~~enableContrastChecker~~), dimensions (aspectRatio, minHeight,
   minWidth), filter (duotone), interactivity (clientNavigation, interactive), layout
   (~~allowJustification~~), shadow, spacing (blockGap, margin, padding), typography
   (fontSize, lineHeight), ~~html~~
 * **Attributes:** allowedVideoProviders, alt, backgroundType, contentPosition,
   customGradient, customOverlayColor, dimRatio, focalPoint, gradient, hasParallax,
   id, isDark, isRepeated, isUserOverlayColor, overlayColor, poster, sizeSlug, tagName,
   templateLock, url, useFeaturedImage

## Description Detail
Add a description to a term.

 * **Name:** [core/description-detail](core-blocks-text/core-block-description-detail.md)
 * **Experimental:** true
 * **Category:** [text](core-blocks-text/index.md)
 * **Parent:** core/description-list
 * **Supports:** anchor, color (background, gradients, link, text), html, interactivity
   (clientNavigation), spacing (margin, padding), splitting, typography (fontSize,
   lineHeight), ~~visibility~~
 * **Attributes:** content, placeholder

## Description List
Create a list of terms and descriptions.

 * **Name:** [core/description-list](core-blocks-text/core-block-description-list.md)
 * **Experimental:** true
 * **Category:** [text](core-blocks-text/index.md)
 * **Allowed Blocks:** core/description-term, core/description-detail
 * **Supports:** anchor, color (background, gradients, link, text), contentRole,
   interactivity (clientNavigation), listView, spacing (margin, padding), typography
   (fontSize, lineHeight), ~~html~~

## Description Term
Add a term to a description list.

 * **Name:** [core/description-term](core-blocks-text/core-block-description-term.md)
 * **Experimental:** true
 * **Category:** [text](core-blocks-text/index.md)
 * **Parent:** core/description-list
 * **Supports:** anchor, color (background, gradients, link, text), html, interactivity
   (clientNavigation), spacing (margin, padding), splitting, typography (fontSize,
   lineHeight), ~~visibility~~
 * **Attributes:** content, placeholder

## Details
Hide and show additional content.

 * **Name:** [core/details](core-blocks-text/core-block-details.md)
 * **Category:** [text](core-blocks-text/index.md)
 * **Supports:** align (full, wide), allowedBlocks, anchor, background (backgroundImage,
   backgroundSize, gradient), color (background, button, gradients, heading, link,
   text), dimensions (minWidth), interactivity (clientNavigation), layout (~~allowEditing~~),
   shadow, spacing (blockGap, margin, padding), typography (fontSize, lineHeight),
   ~~html~~
 * **Attributes:** name, placeholder, showContent, summary

## Embed
Add a block that displays content pulled from other sites.

 * **Name:** [core/embed](core-blocks-embed/core-block-embed.md)
 * **Category:** [embed](core-blocks-embed/index.md)
 * **Supports:** align, anchor, dimensions (minHeight, minWidth), interactivity
   (clientNavigation), spacing (margin, padding)
 * **Attributes:** allowResponsive, caption, previewable, providerNameSlug, responsive,
   type, url

## File
Add a link to a downloadable file.

 * **Name:** [core/file](core-blocks-media/core-block-file.md)
 * **Category:** [media](core-blocks-media/index.md)
 * **Supports:** align, anchor, background (backgroundImage, backgroundSize, gradient),
   color (background, gradients, link, ~~text~~), dimensions (minHeight, minWidth),
   interactivity, shadow, spacing (margin, padding), typography (fontSize, lineHeight)
 * **Attributes:** blob, displayPreview, downloadButtonText, fileId, fileName, href,
   id, previewHeight, showDownloadButton, textLinkHref, textLinkTarget

## Footnotes
Display footnotes added to the page.

 * **Name:** [core/footnotes](core-blocks-text/core-block-footnotes.md)
 * **Category:** [text](core-blocks-text/index.md)
 * **Supports:** anchor, background (backgroundImage, backgroundSize, gradient),
   color (background, link, text), dimensions (minHeight, minWidth), interactivity
   (clientNavigation), shadow, spacing (margin, padding), typography (fontSize,
   lineHeight), ~~html~~, ~~inserter~~, ~~multiple~~, ~~reusable~~

## Classic
Use the classic WordPress editor.

 * **Name:** [core/freeform](core-blocks-text/core-block-freeform.md)
 * **Category:** [text](core-blocks-text/index.md)
 * **Supports:** ~~className~~, ~~customCSS~~, ~~customClassName~~, ~~lock~~, ~~renaming~~,
   ~~reusable~~, ~~visibility~~
 * **Attributes:** content

## Gallery
Display multiple images in a rich gallery.

 * **Name:** [core/gallery](core-blocks-media/core-block-gallery.md)
 * **Category:** [media](core-blocks-media/index.md)
 * **Allowed Blocks:** core/image
 * **Supports:** align, anchor, background (backgroundImage, backgroundSize, gradient),
   color (background, gradients, ~~text~~), dimensions (minHeight, minWidth), filter
   (duotone), interactivity (clientNavigation), layout (allowEditing, allowSizingOnChildren,
   default, ~~allowInheriting~~, ~~allowJustification~~, ~~allowOrientation~~, ~~allowSwitching~~,
   ~~allowVerticalAlignment~~, ~~allowWrap~~), listView, shadow, spacing (blockGap,
   margin, padding), units (em, px, rem, vh, vw), ~~html~~
 * **Attributes:** allowResize, aspectRatio, caption, captionPosition, columns,
   dynamicContent, fixedHeight, ids, imageCrop, images, linkTarget, linkTo, navigationButtonType,
   randomOrder, shortCodeTransforms, sizeSlug

## Group
Gather blocks in a layout container.

 * **Name:** [core/group](core-blocks-design/core-block-group.md)
 * **Category:** [design](core-blocks-design/index.md)
 * **Supports:** align (full, wide), allowedBlocks, anchor, ariaLabel, background
   (backgroundImage, backgroundSize, gradient), color (background, button, gradients,
   heading, link, text), dimensions (minHeight, minWidth), interactivity (clientNavigation),
   layout (allowSizingOnChildren), position (sticky), shadow, spacing (blockGap,
   margin, padding), transform (rotate, scale, translate), typography (fontSize,
   lineHeight, textColumns), ~~html~~
 * **Attributes:** tagName, templateLock

## Heading
Introduce new sections and organize content to help visitors (and search engines)
understand the structure of your content.

 * **Name:** [core/heading](core-blocks-text/core-block-heading.md)
 * **Category:** [text](core-blocks-text/index.md)
 * **Supports:** __unstablePasteTextInline, align (full, wide), anchor, background
   (backgroundClip, backgroundImage, backgroundSize, gradient), className, color
   (background, gradients, link, text), dimensions (minHeight, minWidth), interactivity
   (clientNavigation), shadow, spacing (margin, padding), splitting, transform (fitContent,
   rotate, scale, translate), typography (fitText, fontSize, lineHeight, textAlign,
   textIndent, textShadow)
 * **Attributes:** content, level, levelOptions, placeholder

## Home Link
Create a link that always points to the homepage of the site. Usually not necessary
if there is already a site title link present in the header.

 * **Name:** [core/home-link](core-blocks-design/core-block-home-link.md)
 * **Category:** [design](core-blocks-design/index.md)
 * **Parent:** core/navigation
 * **Supports:** anchor, background (backgroundImage, backgroundSize, gradient),
   dimensions (minHeight, minWidth), interactivity (clientNavigation), shadow, spacing
   (margin, padding), typography (fontSize, lineHeight), ~~html~~, ~~reusable~~
 * **Attributes:** description, label, opensInNewTab

## Custom HTML
Add custom HTML code and preview it as you edit.

 * **Name:** [core/html](core-blocks-widgets/core-block-html.md)
 * **Category:** [widgets](core-blocks-widgets/index.md)
 * **Supports:** interactivity (clientNavigation), listView, ~~className~~, ~~customCSS~~,
   ~~customClassName~~, ~~html~~, ~~visibility~~
 * **Attributes:** content

## Icon
Insert an SVG icon.

 * **Name:** [core/icon](core-blocks-media/core-block-icon.md)
 * **Category:** [media](core-blocks-media/index.md)
 * **Supports:** align (center, left, right), anchor, ariaLabel, background (backgroundImage,
   backgroundSize, gradient), color (background, text), dimensions (minHeight, minWidth,
   width), interactivity (clientNavigation), shadow, spacing (margin, padding),
   ~~html~~
 * **Attributes:** flipHorizontal, flipVertical, icon, rotation

## Image
Insert an image to make a visual statement.

 * **Name:** [core/image](core-blocks-media/core-block-image.md)
 * **Category:** [media](core-blocks-media/index.md)
 * **Supports:** align (center, full, left, right, wide), anchor, color (~~background~~,
   ~~text~~), filter (duotone), interactivity, shadow, spacing (margin), transform
   (fitContent, rotate, scale, translate)
 * **Attributes:** alt, aspectRatio, blob, caption, captionPosition, focalPoint,
   height, href, id, isDecorative, lightbox, linkClass, linkDestination, linkTarget,
   rel, scale, sizeSlug, title, url, width

## Latest Comments
Display a list of your most recent comments.

 * **Name:** [core/latest-comments](core-blocks-widgets/core-block-latest-comments.md)
 * **Category:** [widgets](core-blocks-widgets/index.md)
 * **Supports:** align, anchor, background (backgroundImage, backgroundSize, gradient),
   color (background, gradients, link, text), dimensions (minHeight, minWidth),
   interactivity (clientNavigation), shadow, spacing (margin, padding), typography
   (fontSize, lineHeight), ~~html~~
 * **Attributes:** commentsToShow, displayAvatar, displayContent, displayDate

## Latest Posts
Display a list of your most recent posts.

 * **Name:** [core/latest-posts](core-blocks-widgets/core-block-latest-posts.md)
 * **Category:** [widgets](core-blocks-widgets/index.md)
 * **Supports:** align, anchor, background (backgroundImage, backgroundSize, gradient),
   color (background, gradients, link, text), dimensions (minHeight, minWidth),
   interactivity (clientNavigation), layout, shadow, spacing (blockGap, margin,
   padding), typography (fontSize, lineHeight), ~~html~~
 * **Attributes:** addLinkToFeaturedImage, categories, displayAuthor, displayFeaturedImage,
   displayPostContent, displayPostContentRadio, displayPostDate, excerptLength,
   featuredImageAlign, featuredImageSizeHeight, featuredImageSizeSlug, featuredImageSizeWidth,
   order, orderBy, postsToShow, selectedAuthor

## List
An organized collection of items displayed in a specific order.

 * **Name:** [core/list](core-blocks-text/core-block-list.md)
 * **Category:** [text](core-blocks-text/index.md)
 * **Allowed Blocks:** core/list-item
 * **Supports:** __unstablePasteTextInline, align (full, wide), anchor, background
   (backgroundImage, backgroundSize, gradient), color (background, gradients, link,
   text), dimensions (minHeight, minWidth), interactivity (clientNavigation), listView,
   shadow, spacing (margin, padding), typography (fontSize, lineHeight), ~~html~~
 * **Attributes:** ordered, placeholder, reversed, start, type, values

## List Item
An individual item within a list.

 * **Name:** [core/list-item](core-blocks-text/core-block-list-item.md)
 * **Category:** [text](core-blocks-text/index.md)
 * **Parent:** core/list
 * **Allowed Blocks:** core/list
 * **Supports:** anchor, background (backgroundImage, backgroundSize, gradient),
   color (background, gradients, link, text), interactivity (clientNavigation),
   shadow, spacing (margin, padding), splitting, typography (fontSize, lineHeight),
   ~~className~~, ~~html~~
 * **Attributes:** content, placeholder

## Login/out
Show login & logout links.

 * **Name:** [core/loginout](core-blocks-theme/core-block-loginout.md)
 * **Category:** [theme](core-blocks-theme/index.md)
 * **Supports:** anchor, background (backgroundImage, backgroundSize, gradient),
   className, color (background, gradients, link, ~~text~~), contentRole, dimensions
   (minHeight, minWidth), interactivity (clientNavigation), shadow, spacing (margin,
   padding), typography (fontSize, lineHeight)
 * **Attributes:** displayLoginAsForm, redirectToCurrent

## Math
Display mathematical notation using LaTeX.

 * **Name:** [core/math](core-blocks-text/core-block-math.md)
 * **Category:** [text](core-blocks-text/index.md)
 * **Supports:** anchor, background (backgroundImage, backgroundSize, gradient),
   color (background, gradients, text), dimensions (minHeight, minWidth), interactivity
   (clientNavigation), shadow, spacing (margin, padding), typography (fontSize),
   ~~html~~
 * **Attributes:** latex, mathML

## Media & Text
Set media and words side-by-side for a richer layout.

 * **Name:** [core/media-text](core-blocks-media/core-block-media-text.md)
 * **Category:** [media](core-blocks-media/index.md)
 * **Supports:** align (full, wide), allowedBlocks, anchor, background (backgroundImage,
   backgroundSize, gradient), color (background, button, gradients, heading, link,
   text), dimensions (minHeight, minWidth), filter (duotone), interactivity (clientNavigation),
   shadow, spacing (margin, padding), typography (fontSize, lineHeight), ~~html~~
 * **Attributes:** align, focalPoint, href, imageFill, isStackedOnMobile, linkClass,
   linkDestination, linkTarget, mediaAlt, mediaId, mediaLink, mediaPosition, mediaSizeSlug,
   mediaType, mediaUrl, mediaWidth, rel, useFeaturedImage, verticalAlignment

## Unsupported
Your site doesn’t include support for this block.

 * **Name:** [core/missing](core-blocks-text/core-block-missing.md)
 * **Category:** [text](core-blocks-text/index.md)
 * **Supports:** interactivity (clientNavigation), ~~className~~, ~~customCSS~~,
   ~~customClassName~~, ~~html~~, ~~inserter~~, ~~lock~~, ~~renaming~~, ~~reusable~~,
   ~~visibility~~
 * **Attributes:** originalContent, originalName, originalUndelimitedContent

## More
Content before this block is shown in the excerpt on blog and archive pages. Where
a theme shows the full content instead, visitors get a “Read more” link to the rest
of the post.

 * **Name:** [core/more](core-blocks-design/core-block-more.md)
 * **Category:** [design](core-blocks-design/index.md)
 * **Supports:** interactivity (clientNavigation), ~~className~~, ~~customCSS~~,
   ~~customClassName~~, ~~html~~, ~~multiple~~, ~~visibility~~
 * **Attributes:** customText, noTeaser

## Navigation
A collection of blocks that allow visitors to get around your site.

 * **Name:** [core/navigation](core-blocks-theme/core-block-navigation.md)
 * **Category:** [theme](core-blocks-theme/index.md)
 * **Allowed Blocks:** core/navigation-link, core/search, core/social-links, core/page-list,
   core/spacer, core/home-link, core/icon, core/site-title, core/site-logo, core/navigation-submenu,
   core/loginout, core/buttons
 * **Supports:** align (full, wide), anchor, ariaLabel, contentRole, inserter, interactivity,
   layout (allowSizingOnChildren, default, ~~allowInheriting~~, ~~allowSwitching~~,
   ~~allowVerticalAlignment~~), spacing (blockGap, units), typography (fontSize,
   lineHeight), ~~html~~, ~~renaming~~
 * **Attributes:** __unstableLocation, backgroundColor, customBackgroundColor, customOverlayBackgroundColor,
   customOverlayTextColor, customTextColor, hasIcon, icon, maxNestingLevel, overlay,
   overlayBackgroundColor, overlayMenu, overlayTextColor, ref, rgbBackgroundColor,
   rgbTextColor, showSubmenuIcon, submenuVisibility, templateLock, textColor

## Navigation Link
Add a page, link, or another item to your navigation.

 * **Name:** [core/navigation-link](core-blocks-design/core-block-navigation-link.md)
 * **Category:** [design](core-blocks-design/index.md)
 * **Parent:** core/navigation
 * **Allowed Blocks:** core/navigation-link, core/navigation-submenu, core/page-list
 * **Supports:** anchor, interactivity (clientNavigation), typography (fontSize,
   lineHeight), ~~html~~, ~~renaming~~, ~~reusable~~
 * **Attributes:** description, id, isTopLevelLink, kind, label, opensInNewTab,
   rel, title, type, url

## Navigation Overlay Close
A customizable button to close overlays.

 * **Name:** [core/navigation-overlay-close](core-blocks-design/core-block-navigation-overlay-close.md)
 * **Category:** [design](core-blocks-design/index.md)
 * **Supports:** color (background, text, ~~gradients~~), dimensions (minHeight,
   minWidth), shadow, spacing (margin, padding), typography (fontSize, lineHeight)
 * **Attributes:** displayMode, text

## Submenu
Add a submenu to your navigation.

 * **Name:** [core/navigation-submenu](core-blocks-design/core-block-navigation-submenu.md)
 * **Category:** [design](core-blocks-design/index.md)
 * **Parent:** core/navigation
 * **Supports:** anchor, interactivity (clientNavigation), shadow, typography (fontSize,
   lineHeight), ~~html~~, ~~reusable~~
 * **Attributes:** description, id, isParentSubmenu, isTopLevelItem, kind, label,
   opensInNewTab, rel, title, type, url

## Page Break
Separate your content into a multi-page experience.

 * **Name:** [core/nextpage](core-blocks-design/core-block-nextpage.md)
 * **Category:** [design](core-blocks-design/index.md)
 * **Parent:** core/post-content
 * **Supports:** interactivity (clientNavigation), ~~className~~, ~~customCSS~~,
   ~~customClassName~~, ~~html~~, ~~visibility~~

## Page List
Display a list of all pages.

 * **Name:** [core/page-list](core-blocks-widgets/core-block-page-list.md)
 * **Category:** [widgets](core-blocks-widgets/index.md)
 * **Allowed Blocks:** core/page-list-item
 * **Supports:** anchor, background (backgroundImage, backgroundSize, gradient),
   color (background, gradients, link, text), contentRole, dimensions (minHeight,
   minWidth), interactivity (clientNavigation), shadow, spacing (margin, padding),
   typography (fontSize, lineHeight), ~~html~~, ~~reusable~~
 * **Attributes:** parentPageID

## Page List Item
Display a page inside a list of all pages.

 * **Name:** [core/page-list-item](core-blocks-widgets/core-block-page-list-item.md)
 * **Category:** [widgets](core-blocks-widgets/index.md)
 * **Parent:** core/page-list
 * **Supports:** anchor, contentRole, interactivity (clientNavigation), ~~html~~,
   ~~inserter~~, ~~lock~~, ~~reusable~~
 * **Attributes:** hasChildren, id, label, link, title

## Paragraph
Start with the basic building block of all narrative.

 * **Name:** [core/paragraph](core-blocks-text/core-block-paragraph.md)
 * **Category:** [text](core-blocks-text/index.md)
 * **Supports:** __unstablePasteTextInline, align (full, wide), anchor, background
   (backgroundClip, backgroundImage, backgroundSize, gradient), color (background,
   gradients, link, text), dimensions (minHeight, minWidth), interactivity (clientNavigation),
   shadow, spacing (margin, padding), splitting, typography (fitText, fontSize,
   lineHeight, textAlign, textColumns, textIndent, textShadow), ~~className~~
 * **Attributes:** content, direction, dropCap, placeholder

## Pattern Placeholder
Show a block pattern.

 * **Name:** [core/pattern](core-blocks-theme/core-block-pattern.md)
 * **Category:** [theme](core-blocks-theme/index.md)
 * **Supports:** interactivity (clientNavigation), ~~html~~, ~~inserter~~, ~~renaming~~,
   ~~visibility~~
 * **Attributes:** slug

## Playlist
Embed a simple playlist.

 * **Name:** [core/playlist](core-blocks-media/core-block-playlist.md)
 * **Category:** [media](core-blocks-media/index.md)
 * **Allowed Blocks:** core/playlist-track
 * **Supports:** align, anchor, background (backgroundImage, backgroundSize, gradient),
   color (background, gradients, link, text), dimensions (minHeight, minWidth),
   interactivity, shadow, spacing (margin, padding), typography (fontSize)
 * **Attributes:** caption, order, showArtists, showImages, showNumbers, showPlayButtonArtwork,
   showTrackLength, showTracklist, type, waveformBackgroundColor, waveformBackgroundGradient,
   waveformColor, waveformGradient, waveformStyle

## Playlist track
Playlist track.

 * **Name:** [core/playlist-track](core-blocks-media/core-block-playlist-track.md)
 * **Category:** [media](core-blocks-media/index.md)
 * **Parent:** core/playlist
 * **Supports:** interactivity (clientNavigation), ~~html~~, ~~reusable~~, ~~visibility~~
 * **Attributes:** album, artist, blob, id, image, imageAlt, length, src, title,
   type

## Author (deprecated)
This block is deprecated. Please use the Avatar block, the Author Name block, and
the Author Biography block instead.

 * **Name:** [core/post-author](core-blocks-theme/core-block-post-author.md)
 * **Category:** [theme](core-blocks-theme/index.md)
 * **Supports:** anchor, color (background, gradients, link, text), filter (duotone),
   interactivity (clientNavigation), spacing (margin, padding), typography (fontSize,
   lineHeight), ~~html~~, ~~inserter~~
 * **Attributes:** avatarSize, byline, isLink, linkTarget, showAvatar, showBio,
   textAlign

## Author Biography
The author biography.

 * **Name:** [core/post-author-biography](core-blocks-theme/core-block-post-author-biography.md)
 * **Category:** [theme](core-blocks-theme/index.md)
 * **Supports:** anchor, background (gradient), color (background, gradients, link,
   text), interactivity (clientNavigation), spacing (margin, padding), typography
   (fontSize, lineHeight, textAlign, textColumns, textIndent)

## Author Name
The author name.

 * **Name:** [core/post-author-name](core-blocks-theme/core-block-post-author-name.md)
 * **Category:** [theme](core-blocks-theme/index.md)
 * **Supports:** anchor, background (backgroundImage, backgroundSize, gradient),
   color (background, gradients, link, text), interactivity (clientNavigation),
   spacing (margin, padding), typography (fontSize, lineHeight, textAlign), ~~html~~
 * **Attributes:** isLink, linkTarget

## Comment (deprecated)
This block is deprecated. Please use the Comments block instead.

 * **Name:** [core/post-comment](core-blocks-theme/core-block-post-comment.md)
 * **Experimental:** pluginOnly
 * **Category:** [theme](core-blocks-theme/index.md)
 * **Allowed Blocks:** core/avatar, core/comment-author-name, core/comment-content,
   core/comment-date, core/comment-edit-link, core/comment-reply-link
 * **Supports:** interactivity (clientNavigation), ~~html~~, ~~inserter~~
 * **Attributes:** commentId

## Comments Count
Display a post’s comments count.

 * **Name:** [core/post-comments-count](core-blocks-theme/core-block-post-comments-count.md)
 * **Category:** [theme](core-blocks-theme/index.md)
 * **Supports:** anchor, background (gradient), color (background, gradients, text),
   interactivity (clientNavigation), spacing (margin, padding), typography (fontSize,
   lineHeight, textAlign), ~~html~~

## Comments Form
Display a post’s comments form.

 * **Name:** [core/post-comments-form](core-blocks-theme/core-block-post-comments-form.md)
 * **Category:** [theme](core-blocks-theme/index.md)
 * **Supports:** anchor, background (backgroundImage, backgroundSize, gradient),
   color (background, button, gradients, heading, link, text), dimensions (minHeight,
   minWidth), spacing (margin, padding), typography (fontSize, lineHeight, textAlign),
   ~~html~~

## Comments Link
Display the link to the current post comments.

 * **Name:** [core/post-comments-link](core-blocks-theme/core-block-post-comments-link.md)
 * **Category:** [theme](core-blocks-theme/index.md)
 * **Supports:** anchor, color (background, link, ~~text~~), interactivity (clientNavigation),
   spacing (margin, padding), typography (fontSize, lineHeight, textAlign), ~~html~~

## Content
Display the contents of a post or page.

 * **Name:** [core/post-content](core-blocks-theme/core-block-post-content.md)
 * **Category:** [theme](core-blocks-theme/index.md)
 * **Supports:** align (full, wide), anchor, background (backgroundImage, backgroundSize,
   gradient), color (background, button, gradients, heading, link, text), dimensions
   (minHeight, minWidth), interactivity (clientNavigation), layout, shadow, spacing
   (blockGap, margin, padding), typography (fontSize, lineHeight, textAlign), ~~html~~
 * **Attributes:** tagName

## Date
Display a custom date.

 * **Name:** [core/post-date](core-blocks-theme/core-block-post-date.md)
 * **Category:** [theme](core-blocks-theme/index.md)
 * **Supports:** anchor, background (gradient), color (background, gradients, link,
   text), interactivity (clientNavigation), spacing (margin, padding), typography
   (fontSize, lineHeight, textAlign), ~~html~~
 * **Attributes:** datetime, format, isLink

## Excerpt
Display the excerpt.

 * **Name:** [core/post-excerpt](core-blocks-theme/core-block-post-excerpt.md)
 * **Category:** [theme](core-blocks-theme/index.md)
 * **Supports:** anchor, background (backgroundImage, backgroundSize, gradient),
   color (background, gradients, link, text), dimensions (minHeight, minWidth),
   interactivity (clientNavigation), shadow, spacing (margin, padding), typography
   (fontSize, lineHeight, textAlign, textColumns), ~~html~~
 * **Attributes:** excerptLength, moreText, showMoreOnNewLine

## Featured Image
Display a post’s featured image.

 * **Name:** [core/post-featured-image](core-blocks-theme/core-block-post-featured-image.md)
 * **Category:** [theme](core-blocks-theme/index.md)
 * **Supports:** align (center, full, left, right, wide), anchor, color (~~background~~,
   ~~text~~), filter (duotone), interactivity (clientNavigation), shadow, spacing
   (margin, padding), ~~html~~
 * **Attributes:** aspectRatio, customGradient, customOverlayColor, dimRatio, gradient,
   height, isLink, linkTarget, overlayColor, rel, scale, sizeSlug, useFirstImageFromPost,
   width

## Post Navigation Link
Display the next or previous post link that is adjacent to the current post.

 * **Name:** [core/post-navigation-link](core-blocks-theme/core-block-post-navigation-link.md)
 * **Category:** [theme](core-blocks-theme/index.md)
 * **Supports:** anchor, background (backgroundImage, backgroundSize, gradient),
   color (background, link, text), dimensions (minHeight, minWidth), interactivity
   (clientNavigation), shadow, spacing (margin, padding), typography (fontSize,
   lineHeight, textAlign), ~~html~~, ~~reusable~~
 * **Attributes:** arrow, label, linkLabel, showTitle, taxonomy, type

## Post Template
Contain the block elements used to render a post, like the title, date, featured
image, content or excerpt, and more.

 * **Name:** [core/post-template](core-blocks-theme/core-block-post-template.md)
 * **Category:** [theme](core-blocks-theme/index.md)
 * **Ancestor:** core/query
 * **Supports:** align (full, wide), anchor, background (backgroundImage, backgroundSize,
   gradient), color (background, button, gradients, heading, link, text), dimensions
   (minHeight, minWidth), interactivity (clientNavigation), layout, shadow, spacing
   (blockGap, margin, padding), typography (fontSize, lineHeight), ~~html~~, ~~reusable~~

## Post Terms
Post terms.

 * **Name:** [core/post-terms](core-blocks-theme/core-block-post-terms.md)
 * **Category:** [theme](core-blocks-theme/index.md)
 * **Supports:** anchor, background (backgroundImage, backgroundSize, gradient),
   color (background, gradients, link, text), dimensions (minHeight, minWidth),
   interactivity (clientNavigation), shadow, spacing (margin, padding), typography
   (fontSize, lineHeight, textAlign), ~~html~~
 * **Attributes:** prefix, separator, suffix, term

## Time to Read
Show minutes required to finish reading the post. Can also show a word count.

 * **Name:** [core/post-time-to-read](core-blocks-theme/core-block-post-time-to-read.md)
 * **Category:** [theme](core-blocks-theme/index.md)
 * **Supports:** anchor, background (backgroundImage, backgroundSize, gradient),
   color (background, gradients, text), dimensions (minHeight, minWidth), interactivity
   (clientNavigation), shadow, spacing (margin, padding), typography (fontSize,
   lineHeight, textAlign), ~~html~~
 * **Attributes:** averageReadingSpeed, displayAsRange, displayMode

## Title
Display the title of a post, page, or any other content-type.

 * **Name:** [core/post-title](core-blocks-theme/core-block-post-title.md)
 * **Category:** [theme](core-blocks-theme/index.md)
 * **Supports:** align (full, wide), anchor, background (backgroundImage, backgroundSize,
   gradient), color (background, gradients, link, text), dimensions (minHeight,
   minWidth), interactivity (clientNavigation), shadow, spacing (margin, padding),
   typography (fitText, fontSize, lineHeight, textAlign, textShadow), ~~html~~
 * **Attributes:** isLink, level, levelOptions, linkTarget, placeholder, rel

## Preformatted
Add text that respects your spacing and tabs, and also allows styling.

 * **Name:** [core/preformatted](core-blocks-text/core-block-preformatted.md)
 * **Category:** [text](core-blocks-text/index.md)
 * **Supports:** anchor, background (backgroundImage, backgroundSize, gradient),
   color (background, gradients, link, text), dimensions (minHeight, minWidth),
   interactivity (clientNavigation), shadow, spacing (margin, padding), typography
   (fontSize, lineHeight)
 * **Attributes:** content

## Pullquote
Give special visual emphasis to a quote from your text.

 * **Name:** [core/pullquote](core-blocks-text/core-block-pullquote.md)
 * **Category:** [text](core-blocks-text/index.md)
 * **Supports:** align (full, left, right, wide), anchor, background (backgroundImage,
   backgroundSize, gradient), color (background, gradients, link, text), dimensions
   (minHeight, minWidth), interactivity (clientNavigation), shadow, spacing (margin,
   padding), typography (fontSize, lineHeight, textAlign, textIndent)
 * **Attributes:** citation, value

## Query Loop
An advanced block that allows displaying post types based on different query parameters
and visual configurations.

 * **Name:** [core/query](core-blocks-theme/core-block-query.md)
 * **Category:** [theme](core-blocks-theme/index.md)
 * **Supports:** align (full, wide), anchor, interactivity, layout, spacing (blockGap),
   ~~html~~
 * **Attributes:** enhancedPagination, namespace, query, queryId, tagName

## No Results
Contain the block elements used to render content when no query results are found.

 * **Name:** [core/query-no-results](core-blocks-theme/core-block-query-no-results.md)
 * **Category:** [theme](core-blocks-theme/index.md)
 * **Ancestor:** core/query
 * **Supports:** align, anchor, background (backgroundImage, backgroundSize, gradient),
   color (background, button, gradients, heading, link, text), dimensions (minHeight,
   minWidth), interactivity (clientNavigation), shadow, spacing (margin, padding),
   typography (fontSize, lineHeight), ~~html~~, ~~reusable~~

## Pagination
Display a paginated navigation to next/previous set of posts, when applicable.

 * **Name:** [core/query-pagination](core-blocks-theme/core-block-query-pagination.md)
 * **Category:** [theme](core-blocks-theme/index.md)
 * **Ancestor:** core/query
 * **Allowed Blocks:** core/query-pagination-previous, core/query-pagination-numbers,
   core/query-pagination-next
 * **Supports:** align, anchor, background (gradient), color (background, gradients,
   link, text), interactivity (clientNavigation), layout (default, ~~allowInheriting~~,
   ~~allowSwitching~~), spacing (blockGap, margin, padding), typography (fontSize,
   lineHeight), ~~html~~, ~~reusable~~
 * **Attributes:** paginationArrow, showLabel

## Next Page
Display the next posts page link.

 * **Name:** [core/query-pagination-next](core-blocks-theme/core-block-query-pagination-next.md)
 * **Category:** [theme](core-blocks-theme/index.md)
 * **Parent:** core/query-pagination
 * **Supports:** anchor, background (gradient), color (background, gradients, ~~text~~),
   interactivity (clientNavigation), spacing (padding), typography (fontSize, lineHeight),
   ~~html~~, ~~reusable~~
 * **Attributes:** label

## Page Numbers
Display a list of page numbers for pagination.

 * **Name:** [core/query-pagination-numbers](core-blocks-theme/core-block-query-pagination-numbers.md)
 * **Category:** [theme](core-blocks-theme/index.md)
 * **Parent:** core/query-pagination
 * **Supports:** anchor, background (gradient), color (background, gradients, ~~text~~),
   interactivity (clientNavigation), spacing (padding), typography (fontSize, lineHeight),
   ~~html~~, ~~reusable~~
 * **Attributes:** midSize

## Previous Page
Display the previous posts page link.

 * **Name:** [core/query-pagination-previous](core-blocks-theme/core-block-query-pagination-previous.md)
 * **Category:** [theme](core-blocks-theme/index.md)
 * **Parent:** core/query-pagination
 * **Supports:** anchor, background (gradient), color (background, gradients, ~~text~~),
   interactivity (clientNavigation), spacing (padding), typography (fontSize, lineHeight),
   ~~html~~, ~~reusable~~
 * **Attributes:** label

## Query Title
Display the query title.

 * **Name:** [core/query-title](core-blocks-theme/core-block-query-title.md)
 * **Category:** [theme](core-blocks-theme/index.md)
 * **Supports:** align (full, wide), anchor, background (gradient), color (background,
   gradients, text), interactivity (clientNavigation), spacing (margin, padding),
   typography (fontSize, lineHeight, textAlign), ~~html~~
 * **Attributes:** level, levelOptions, showPrefix, showSearchTerm, type

## Query Total
Display the total number of results in a query.

 * **Name:** [core/query-total](core-blocks-theme/core-block-query-total.md)
 * **Category:** [theme](core-blocks-theme/index.md)
 * **Ancestor:** core/query
 * **Supports:** align (full, wide), anchor, background (backgroundImage, backgroundSize,
   gradient), color (background, gradients, text), dimensions (minHeight, minWidth),
   interactivity (clientNavigation), shadow, spacing (margin, padding), typography
   (fontSize, lineHeight), ~~html~~
 * **Attributes:** displayType

## Quote
Give quoted text visual emphasis.

 * **Name:** [core/quote](core-blocks-text/core-block-quote.md)
 * **Category:** [text](core-blocks-text/index.md)
 * **Supports:** align (full, left, right, wide), allowedBlocks, anchor, background
   (backgroundImage, backgroundSize, gradient), color (background, button, gradients,
   heading, link, text), dimensions (minHeight, minWidth), interactivity (clientNavigation),
   layout (~~allowEditing~~), shadow, spacing (blockGap, margin, padding), typography
   (fontSize, lineHeight), ~~html~~
 * **Attributes:** citation, textAlign, value

## Read More
Display the link of a post, page, or any other content-type.

 * **Name:** [core/read-more](core-blocks-theme/core-block-read-more.md)
 * **Category:** [theme](core-blocks-theme/index.md)
 * **Supports:** anchor, background (backgroundImage, backgroundSize, gradient),
   color (background, gradients, text), dimensions (minHeight, minWidth), interactivity
   (clientNavigation), shadow, spacing (margin, padding), typography (fontSize,
   lineHeight), ~~html~~
 * **Attributes:** content, linkTarget

## RSS
Display entries from any RSS or Atom feed.

 * **Name:** [core/rss](core-blocks-widgets/core-block-rss.md)
 * **Category:** [widgets](core-blocks-widgets/index.md)
 * **Supports:** align, anchor, background (backgroundImage, backgroundSize, gradient),
   color (background, gradients, link, text), dimensions (minHeight, minWidth),
   interactivity (clientNavigation), shadow, spacing (margin, padding), typography
   (fontSize, lineHeight, textAlign), ~~html~~
 * **Attributes:** blockLayout, columns, displayAuthor, displayDate, displayExcerpt,
   excerptLength, feedURL, itemsToShow, openInNewTab, rel

## Search
Help visitors find your content.

 * **Name:** [core/search](core-blocks-widgets/core-block-search.md)
 * **Category:** [widgets](core-blocks-widgets/index.md)
 * **Supports:** align (center, left, right), anchor, background (gradient), color
   (background, gradients, text), dimensions (minHeight, minWidth), interactivity,
   shadow, spacing (margin, padding), typography (fontSize, lineHeight), ~~html~~
 * **Attributes:** buttonPosition, buttonText, buttonUseIcon, label, placeholder,
   query, showLabel, tagName, width, widthUnit

## Separator
Create a break between ideas or sections with a horizontal separator.

 * **Name:** [core/separator](core-blocks-design/core-block-separator.md)
 * **Category:** [design](core-blocks-design/index.md)
 * **Supports:** align (center, full, wide), anchor, color (background, gradients,
   ~~enableContrastChecker~~, ~~text~~), interactivity (clientNavigation), spacing
   (margin)
 * **Attributes:** opacity, tagName

## Shortcode
Insert additional custom elements with a WordPress shortcode.

 * **Name:** [core/shortcode](core-blocks-widgets/core-block-shortcode.md)
 * **Category:** [widgets](core-blocks-widgets/index.md)
 * **Supports:** ~~className~~, ~~customCSS~~, ~~customClassName~~, ~~html~~, ~~visibility~~
 * **Attributes:** text

## Site Logo
Display an image to represent this site. Update this block and the changes apply
everywhere.

 * **Name:** [core/site-logo](core-blocks-theme/core-block-site-logo.md)
 * **Category:** [theme](core-blocks-theme/index.md)
 * **Supports:** align, anchor, color (~~background~~, ~~text~~), filter (duotone),
   interactivity (clientNavigation), shadow, spacing (margin, padding), ~~alignWide~~,
   ~~html~~
 * **Attributes:** isLink, linkTarget, shouldSyncIcon, width

## Site Tagline
Describe in a few words what this site is about. This is important for search results,
sharing on social media, and gives overall clarity to visitors.

 * **Name:** [core/site-tagline](core-blocks-theme/core-block-site-tagline.md)
 * **Category:** [theme](core-blocks-theme/index.md)
 * **Supports:** align (full, wide), anchor, background (backgroundImage, backgroundSize,
   gradient), color (background, gradients, text), contentRole, dimensions (minHeight,
   minWidth), interactivity (clientNavigation), shadow, spacing (margin, padding),
   typography (fitText, fontSize, lineHeight, textAlign), ~~html~~
 * **Attributes:** level, levelOptions

## Site Title
Display the name of this site. Update the block, and the changes apply everywhere
it’s used. This will also appear in the browser title bar and in search results.

 * **Name:** [core/site-title](core-blocks-theme/core-block-site-title.md)
 * **Category:** [theme](core-blocks-theme/index.md)
 * **Supports:** align (full, wide), anchor, background (backgroundImage, backgroundSize,
   gradient), color (background, gradients, link, text), dimensions (minHeight,
   minWidth), interactivity (clientNavigation), shadow, spacing (margin, padding),
   typography (fitText, fontSize, lineHeight, textAlign), ~~html~~
 * **Attributes:** isLink, level, levelOptions, linkTarget

## Social Icon
Display an icon linking to a social profile or site.

 * **Name:** [core/social-link](core-blocks-widgets/core-block-social-link.md)
 * **Category:** [widgets](core-blocks-widgets/index.md)
 * **Parent:** core/social-links
 * **Supports:** anchor, interactivity (clientNavigation), ~~html~~, ~~reusable~~
 * **Attributes:** label, rel, service, url

## Social Icons
Display icons linking to your social profiles or sites.

 * **Name:** [core/social-links](core-blocks-widgets/core-block-social-links.md)
 * **Category:** [widgets](core-blocks-widgets/index.md)
 * **Allowed Blocks:** core/social-link
 * **Supports:** align (center, left, right), anchor, background (gradient), color
   (background, gradients, ~~enableContrastChecker~~, ~~text~~), contentRole, interactivity
   (clientNavigation), layout (default, ~~allowInheriting~~, ~~allowSwitching~~,
   ~~allowVerticalAlignment~~), listView, shadow, spacing (blockGap, margin, padding,
   units), ~~html~~
 * **Attributes:** customIconBackgroundColor, customIconColor, iconBackgroundColor,
   iconBackgroundColorValue, iconColor, iconColorValue, openInNewTab, showLabels,
   size

## Spacer
Add white space between blocks and customize its height.

 * **Name:** [core/spacer](core-blocks-design/core-block-spacer.md)
 * **Category:** [design](core-blocks-design/index.md)
 * **Supports:** anchor, interactivity (clientNavigation), spacing (margin)
 * **Attributes:** height, width

## Tab List
Display the tab buttons for a tabbed interface.

 * **Name:** [core/tab-list](core-blocks-design/core-block-tab-list.md)
 * **Category:** [design](core-blocks-design/index.md)
 * **Parent:** core/tabs
 * **Supports:** ariaLabel, background (backgroundImage, backgroundSize, gradient),
   color (background, text), layout (default, ~~allowOrientation~~, ~~allowVerticalAlignment~~,
   ~~allowWrap~~), shadow, spacing (blockGap, padding), typography (fontSize, lineHeight),
   ~~html~~, ~~lock~~, ~~visibility~~
 * **Attributes:** tabs

## Tab Panel
Content for a tab in a tabbed interface.

 * **Name:** [core/tab-panel](core-blocks-design/core-block-tab-panel.md)
 * **Category:** [design](core-blocks-design/index.md)
 * **Parent:** core/tab-panels
 * **Supports:** anchor, background (backgroundImage, backgroundSize, gradient),
   color (background, button, heading, link, text), layout, shadow, spacing (blockGap,
   padding), typography (fontSize, lineHeight), ~~html~~, ~~visibility~~
 * **Attributes:** label

## Tab Panels
Container for tab panel content in a tabbed interface.

 * **Name:** [core/tab-panels](core-blocks-design/core-block-tab-panels.md)
 * **Category:** [design](core-blocks-design/index.md)
 * **Parent:** core/tabs
 * **Allowed Blocks:** core/tab-panel
 * **Supports:** background (backgroundImage, backgroundSize, gradient), color (background,
   button, heading, link, text), dimensions (minHeight), shadow, spacing (padding),
   typography (fontSize, lineHeight), ~~html~~, ~~lock~~, ~~visibility~~

## Table
Create structured content in rows and columns to display information.

 * **Name:** [core/table](core-blocks-text/core-block-table.md)
 * **Category:** [text](core-blocks-text/index.md)
 * **Supports:** align, anchor, background (gradient), color (background, gradients,
   link, text), interactivity (clientNavigation), spacing (margin, padding), typography
   (fontSize, lineHeight, textAlign)
 * **Attributes:** body, caption, foot, hasFixedLayout, head

## Table of Contents
Summarize your post with a list of headings. Add HTML anchors to Heading blocks
to link them here.

 * **Name:** [core/table-of-contents](core-blocks-design/core-block-table-of-contents.md)
 * **Experimental:** pluginOnly
 * **Category:** [design](core-blocks-design/index.md)
 * **Supports:** anchor, ariaLabel, background (backgroundImage, backgroundSize,
   gradient), color (background, gradients, link, text), interactivity (clientNavigation),
   shadow, spacing (margin, padding), typography (fontSize, lineHeight, textAlign),
   ~~html~~
 * **Attributes:** maxLevel, onlyIncludeCurrentPage, ordered

## Tabs
Display content in a tabbed interface to help users navigate detailed content with
ease.

 * **Name:** [core/tabs](core-blocks-design/core-block-tabs.md)
 * **Category:** [design](core-blocks-design/index.md)
 * **Allowed Blocks:** core/tab-list, core/tab-panels
 * **Supports:** align, anchor, background (backgroundImage, backgroundSize, gradient),
   color (background, button, heading, link, text), dimensions (minWidth), interactivity,
   layout (~~allowEditing~~), shadow, spacing (blockGap, margin, padding), typography
   (fontSize, lineHeight), ~~html~~
 * **Attributes:** activeTabIndex, editorActiveTabIndex

## Tag Cloud
A cloud of popular keywords, each sized by how often it appears.

 * **Name:** [core/tag-cloud](core-blocks-widgets/core-block-tag-cloud.md)
 * **Category:** [widgets](core-blocks-widgets/index.md)
 * **Supports:** align, anchor, background (backgroundImage, backgroundSize, gradient),
   color (background, link, ~~text~~), interactivity (clientNavigation), shadow,
   spacing (margin, padding), typography (lineHeight), ~~html~~
 * **Attributes:** largestFontSize, numberOfTags, showTagCounts, smallestFontSize,
   taxonomy

## Template Part
Edit the different global regions of your site, like the header, footer, sidebar,
or create your own.

 * **Name:** [core/template-part](core-blocks-theme/core-block-template-part.md)
 * **Category:** [theme](core-blocks-theme/index.md)
 * **Supports:** align, interactivity (clientNavigation), ~~html~~, ~~renaming~~,
   ~~reusable~~
 * **Attributes:** area, slug, tagName, theme

## Term Post Count
Display the post count of a taxonomy term.

 * **Name:** [core/term-count](core-blocks-theme/core-block-term-count.md)
 * **Category:** [theme](core-blocks-theme/index.md)
 * **Supports:** anchor, background (backgroundImage, backgroundSize, gradient),
   color (background, gradients, text), dimensions (minHeight, minWidth), interactivity
   (clientNavigation), shadow, spacing (margin, padding), typography (fontSize,
   lineHeight, textAlign), ~~html~~
 * **Attributes:** bracketType

## Term Description
Display the description of categories, tags and custom taxonomies when viewing an
archive.

 * **Name:** [core/term-description](core-blocks-theme/core-block-term-description.md)
 * **Category:** [theme](core-blocks-theme/index.md)
 * **Supports:** align (full, wide), anchor, background (backgroundImage, backgroundSize,
   gradient), color (background, link, text), dimensions (minHeight, minWidth),
   interactivity (clientNavigation), shadow, spacing (margin, padding), typography
   (fontSize, lineHeight, textAlign), ~~html~~

## Term Name
Display the name of a taxonomy term.

 * **Name:** [core/term-name](core-blocks-theme/core-block-term-name.md)
 * **Category:** [theme](core-blocks-theme/index.md)
 * **Supports:** align (full, wide), anchor, background (backgroundImage, backgroundSize,
   gradient), color (background, gradients, link, text), dimensions (minHeight,
   minWidth), interactivity (clientNavigation), shadow, spacing (margin, padding),
   typography (fontSize, lineHeight, textAlign), ~~html~~
 * **Attributes:** isLink, level, levelOptions

## Term Template
Contain the block elements used to render a taxonomy term, like the name, description,
and more.

 * **Name:** [core/term-template](core-blocks-theme/core-block-term-template.md)
 * **Category:** [theme](core-blocks-theme/index.md)
 * **Ancestor:** core/terms-query
 * **Supports:** align (full, wide), anchor, background (backgroundImage, backgroundSize,
   gradient), color (background, button, gradients, heading, link, text), dimensions
   (minHeight, minWidth), interactivity (clientNavigation), layout, shadow, spacing
   (blockGap, margin, padding), typography (fontSize, lineHeight), ~~html~~, ~~reusable~~

## Terms Query
An advanced block that allows displaying taxonomy terms based on different query
parameters and visual configurations.

 * **Name:** [core/terms-query](core-blocks-theme/core-block-terms-query.md)
 * **Category:** [theme](core-blocks-theme/index.md)
 * **Supports:** align (full, wide), anchor, interactivity, layout, spacing (blockGap,
   margin, padding), ~~html~~
 * **Attributes:** tagName, termQuery

## Text Columns (deprecated)
This block is deprecated. Please use the Columns block instead.

 * **Name:** [core/text-columns](core-blocks-design/core-block-text-columns.md)
 * **Category:** [design](core-blocks-design/index.md)
 * **Supports:** interactivity (clientNavigation), ~~inserter~~
 * **Attributes:** columns, content, width

## Poetry
Insert poetry. Use special spacing formats. Or quote song lyrics.

 * **Name:** [core/verse](core-blocks-text/core-block-verse.md)
 * **Category:** [text](core-blocks-text/index.md)
 * **Supports:** anchor, background (backgroundImage, backgroundSize, gradient),
   color (background, gradients, link, text), dimensions (minHeight, minWidth),
   interactivity (clientNavigation), shadow, spacing (margin, padding), typography
   (fitText, fontSize, lineHeight, textAlign, textColumns, textIndent)
 * **Attributes:** content

## Video
Embed a video from your media library or upload a new one.

 * **Name:** [core/video](core-blocks-media/core-block-video.md)
 * **Category:** [media](core-blocks-media/index.md)
 * **Supports:** align, anchor, dimensions (minHeight, minWidth), filter (duotone),
   interactivity (clientNavigation, interactive), shadow, spacing (margin, padding),
   transform (rotate, scale, translate)
 * **Attributes:** autoplay, blob, caption, controls, height, id, loop, muted, playsInline,
   poster, preload, src, tracks, width
