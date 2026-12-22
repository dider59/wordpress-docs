---
title: "Plugin API Hooks"
handbook: "themes"
url: "https://developer.wordpress.org/themes/advanced-topics/plugin-api-hooks/"
order: 67
depth: 1
last_modified: "January 26, 2024"
prev: "https://developer.wordpress.org/themes/advanced-topics/theme-testing/"
next: "https://developer.wordpress.org/themes/advanced-topics/ui-best-practices/"
---
# Plugin API Hooks

A theme should work well with WordPress plugins. Plugins add functionality by using
actions and filters, which are collectively called hooks (see [Plugin API](https://codex.wordpress.org/Plugin_API) for
more information).

Most hooks are executed internally by WordPress, so your theme does not need special
tags for them to work. However, a few hooks need to be included in your theme templates.
These hooks are fired by special Template Tags:

 [wp_head()](https://developer.wordpress.org/reference/functions/wp_head/) Goes
at the end of the <head> element of a theme’s _header.php_ template file.   [wp_body_open()](https://developer.wordpress.org/reference/functions/wp_body_open/)
Goes at the begining of the <body> element of a theme’s _header.php_ template file.
[wp_footer()](https://developer.wordpress.org/reference/functions/wp_footer/) Goes
in _footer.php_, just before the closing </body> tag.   [wp_meta()](https://developer.wordpress.org/reference/functions/wp_meta/)
Typically goes in the <li>Meta</li> section of a Theme’s menu or sidebar.   [comment_form()](https://developer.wordpress.org/reference/functions/comment_form/)
Goes in _comments.php_ directly before the file’s closing tag (</div>).

Take a look at a core theme’s templates for examples of how these hooks are used.
