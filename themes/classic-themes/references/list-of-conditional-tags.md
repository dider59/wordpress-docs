---
title: "List of Conditional Tags"
handbook: "themes"
url: "https://developer.wordpress.org/themes/classic-themes/references/list-of-conditional-tags/"
order: 135
depth: 2
last_modified: "May 20, 2026"
prev: "https://developer.wordpress.org/themes/classic-themes/references/list-of-template-tags/"
next: "https://developer.wordpress.org/themes/credits/"
---
# List of Conditional Tags

Conditional Tags are a boolean data type that can be used in your Template Files
to alter the display of content depending on the conditions that the current page
matches. They tell WordPress what code to display under specific conditions. Conditional
Tags usually work with PHP [if](http://php.net/manual/en/control-structures.if.php) /[else](http://php.net/manual/en/control-structures.else.php)
Conditional Statements and have a close relation with WordPress [Template Hierarchy](https://codex.wordpress.org/Template_Hierarchy).

**Warning: You can only use conditional query tags after the [WP_Query](https://developer.wordpress.org/reference/classes/wp_query/)
is set up or with an [action hook](https://codex.wordpress.org/Plugin_API/Action_Reference#Actions_Run_During_a_Typical_Request).**

## Complete List of Conditional Tags
 * [is_front_page()](https://codex.wordpress.org/Function_Reference/is_front_page)
 * [is_home()](https://codex.wordpress.org/Function_Reference/is_home)
 * [is_front_page()](https://codex.wordpress.org/Function_Reference/is_front_page)
 * [is_home()](https://codex.wordpress.org/Function_Reference/is_home)
 * [is_admin()](https://codex.wordpress.org/Function_Reference/is_admin)
 * [is_network_admin()](https://codex.wordpress.org/Function_Reference/is_network_admin)
 * [is_admin_bar_showing()](https://codex.wordpress.org/Function_Reference/is_admin_bar_showing)
 * [is_single()](https://codex.wordpress.org/Function_Reference/is_single)
 * [is_sticky()](https://codex.wordpress.org/Function_Reference/is_sticky)
 * [is_post_type_hierarchical( $post_type )](https://codex.wordpress.org/Function_Reference/is_post_type_hierarchical)
 * [is_post_type_archive()](https://codex.wordpress.org/Function_Reference/is_post_type_archive)
 * [is_comments_popup()](https://codex.wordpress.org/Function_Reference/is_comments_popup)
 * [comments_open()](https://codex.wordpress.org/Function_Reference/comments_open)
 * [pings_open()](https://codex.wordpress.org/Function_Reference/pings_open)
 * [is_page()](https://codex.wordpress.org/Function_Reference/is_page)
 * [is_page_template()](https://codex.wordpress.org/Function_Reference/is_page_template)
 * [is_category( $category )](https://codex.wordpress.org/Function_Reference/is_category)
 * [is_tag()](https://codex.wordpress.org/Function_Reference/is_tag)
 * [is_tax()](https://codex.wordpress.org/Function_Reference/is_tax)
 * [has_term()](https://codex.wordpress.org/Function_Reference/has_term)
 * [term_exists( $term, $taxonomy, $parent )](https://codex.wordpress.org/Function_Reference/term_exists)
 * [is_taxonomy_hierarchical( $taxonomy )](https://codex.wordpress.org/Function_Reference/is_taxonomy_hierarchical)
 * [taxonomy_exists( $taxonomy )](https://codex.wordpress.org/Function_Reference/taxonomy_exists)
 * [is_author()](https://codex.wordpress.org/Function_Reference/is_author)
 * [is_date()](https://codex.wordpress.org/Function_Reference/is_date)
 * [is_year()](https://codex.wordpress.org/Function_Reference/is_year)
 * [is_month()](https://codex.wordpress.org/Function_Reference/is_month)
 * [is_day()](https://codex.wordpress.org/Function_Reference/is_day)
 * [is_time()](https://codex.wordpress.org/Function_Reference/is_time)
 * [is_new_day()](https://codex.wordpress.org/Function_Reference/is_new_day)
 * [is_archive()](https://codex.wordpress.org/Function_Reference/is_archive)
 * [is_search()](https://codex.wordpress.org/Function_Reference/is_search)
 * [is_404()](https://codex.wordpress.org/Function_Reference/is_404)
 * [is_paged()](https://codex.wordpress.org/Function_Reference/is_paged)
 * [is_attachment()](https://codex.wordpress.org/Function_Reference/is_attachment)
 * [wp_attachment_is_image( $post_id )](https://codex.wordpress.org/Function_Reference/wp_attachment_is_image)
 * [is_local_attachment( $url )](https://codex.wordpress.org/Function_Reference/is_local_attachment)
 * [is_singular()](https://codex.wordpress.org/Function_Reference/is_singular)
 * [post_type_exists( $post_type )](https://codex.wordpress.org/Function_Reference/post_type_exists)
 * [is_main_query()](https://codex.wordpress.org/Function_Reference/is_main_query)
 * [is_new_day()](https://codex.wordpress.org/Function_Reference/is_new_day)
 * [is_feed()](https://codex.wordpress.org/Function_Reference/is_feed)
 * [is_trackback()](https://codex.wordpress.org/Function_Reference/is_trackback)
 * [is_preview()](https://codex.wordpress.org/Function_Reference/is_preview)
 * [in_the_loop()](https://codex.wordpress.org/Function_Reference/in_the_loop)
 * [is_dynamic_sidebar()](https://codex.wordpress.org/Function_Reference/is_dynamic_sidebar)
 * [is_active_sidebar()](https://codex.wordpress.org/Function_Reference/is_active_sidebar)
 * [is_active_widget( $widget_callback, $widget_id )](https://codex.wordpress.org/Function_Reference/is_active_widget)
 * [is_blog_installed()](https://codex.wordpress.org/Function_Reference/is_blog_installed)
 * [is_rtl()](https://codex.wordpress.org/Function_Reference/is_rtl)
 * [is_multisite()](https://codex.wordpress.org/Function_Reference/is_multisite)
 * [is_main_site()](https://codex.wordpress.org/Function_Reference/is_main_site)
 * [is_super_admin()](https://codex.wordpress.org/Function_Reference/is_super_admin)
 * [is_user_logged_in()](https://codex.wordpress.org/Function_Reference/is_user_logged_in)
 * [email_exists( $email )](https://codex.wordpress.org/Function_Reference/email_exists)
 * [username_exists( $username )](https://codex.wordpress.org/Function_Reference/username_exists)
 * [is_plugin_active( $path )](https://codex.wordpress.org/Function_Reference/is_plugin_active)
 * [is_plugin_inactive( $path )](https://codex.wordpress.org/Function_Reference/is_plugin_inactive)
 * [is_plugin_active_for_network( $path )](https://codex.wordpress.org/Function_Reference/is_plugin_active_for_network)
 * [is_plugin_page()](https://codex.wordpress.org/Function_Reference/is_plugin_page)
 * [is_child_theme()](https://codex.wordpress.org/Function_Reference/is_child_theme)
 * [current_theme_supports()](https://codex.wordpress.org/Function_Reference/current_theme_supports)
 * [has_post_thumbnail( $post_id )](https://codex.wordpress.org/Function_Reference/has_post_thumbnail)
 * [wp_script_is( $handle, $list )](https://codex.wordpress.org/Function_Reference/wp_script_is)

## The Conditions For …
All of the Conditional Tags test to see whether a certain condition is met, and
then returns either TRUE or FALSE. The conditions under which various tags output
TRUE is listed below. Those tags which can accept parameters are so noted.

### The Main Page
 * [is_home()](https://codex.wordpress.org/Function_Reference/is_home)

### The Front Page
 * [is_front_page()](https://codex.wordpress.org/Function_Reference/is_front_page)

### The Blog Page
 * [is_front_page()](https://codex.wordpress.org/Function_Reference/is_front_page)
 * [is_home()](https://codex.wordpress.org/Function_Reference/is_home)

### A Single Post Page
 * [is_single()](https://codex.wordpress.org/Function_Reference/is_single)

### A PAGE Page
 * [is_page()](https://codex.wordpress.org/Function_Reference/is_page)
 * [is_page_template()](https://codex.wordpress.org/Function_Reference/is_page_template)

### Has Post Thumbnail
 * [has_post_thumbnail( $post_id )](https://codex.wordpress.org/Function_Reference/has_post_thumbnail)

### A Single Page, a Single Post, an Attachment or Any Other Custom Post Type
 * [is_singular()](https://codex.wordpress.org/Function_Reference/is_singular)

### A Category Page
 * [is_category( $category )](https://codex.wordpress.org/Function_Reference/is_category)

### A Tag Page
 * [is_tag()](https://codex.wordpress.org/Function_Reference/is_tag)
 * [has_tag()](https://codex.wordpress.org/Function_Reference/has_tag)

### A Taxonomy Page (and related)
 * [is_tax()](https://codex.wordpress.org/Function_Reference/is_tax)
 * [has_term()](https://codex.wordpress.org/Function_Reference/has_term)
 * [term_exists( $term, $taxonomy, $parent )](https://codex.wordpress.org/Function_Reference/term_exists)
 * [is_taxonomy_hierarchical( $taxonomy )](https://codex.wordpress.org/Function_Reference/is_taxonomy_hierarchical)
 * [taxonomy_exists( $taxonomy )](https://codex.wordpress.org/Function_Reference/taxonomy_exists)

### An Author Page
 * [is_author()](https://codex.wordpress.org/Function_Reference/is_author)

### A Date Page
 * [is_date()](https://codex.wordpress.org/Function_Reference/is_date)
 * [is_year()](https://codex.wordpress.org/Function_Reference/is_year)
 * [is_month()](https://codex.wordpress.org/Function_Reference/is_month)
 * [is_day()](https://codex.wordpress.org/Function_Reference/is_day)
 * [is_time()](https://codex.wordpress.org/Function_Reference/is_time)
 * [is_new_day()](https://codex.wordpress.org/Function_Reference/is_new_day)

### Any Archive Page
 * [is_archive()](https://codex.wordpress.org/Function_Reference/is_archive)

### A Search Result Page
 * [is_search()](https://codex.wordpress.org/Function_Reference/is_search)

### A 404 Not Found Page
 * [is_404()](https://codex.wordpress.org/Function_Reference/is_404)

### Is Dynamic SideBar
 * [is_dynamic_sidebar()](https://codex.wordpress.org/Function_Reference/is_dynamic_sidebar)

### Is Sidebar Active
 * [is_active_sidebar()](https://codex.wordpress.org/Function_Reference/is_active_sidebar)

### Is Widget Active
 * [is_active_widget( $widget_callback, $widget_id )](https://codex.wordpress.org/Function_Reference/is_active_widget)

### Is User Logged in
 * [is_user_logged_in()](https://codex.wordpress.org/Function_Reference/is_user_logged_in)

### Email Exists
 * [email_exists( $email )](https://codex.wordpress.org/Function_Reference/email_exists)

### Username Exists
 * [username_exists( $username )](https://codex.wordpress.org/Function_Reference/username_exists)

### A Paged Page
 * [is_paged()](https://codex.wordpress.org/Function_Reference/is_paged)

### Right To Left Reading
 * [is_rtl()](https://codex.wordpress.org/Function_Reference/is_rtl)

### An Attachment
 * [is_attachment()](https://codex.wordpress.org/Function_Reference/is_attachment)

### Attachment Is Image
 * [wp_attachment_is_image( $post_id )](https://codex.wordpress.org/Function_Reference/wp_attachment_is_image)

### A Local Attachment
 * [is_local_attachment( $url )](https://codex.wordpress.org/Function_Reference/is_local_attachment)

### Post Type Exists
 * [post_type_exists( $post_type )](https://codex.wordpress.org/Function_Reference/post_type_exists)

### Is Main Query
 * [is_main_query()](https://codex.wordpress.org/Function_Reference/is_main_query)

### A New Day
 * [is_new_day()](https://codex.wordpress.org/Function_Reference/is_new_day)

### A Syndication
 * [is_feed()](https://codex.wordpress.org/Function_Reference/is_feed)

### A Trackback
 * [is_trackback()](https://codex.wordpress.org/Function_Reference/is_trackback)

### A Preview
 * [is_preview()](https://codex.wordpress.org/Function_Reference/is_preview)

### Has An Excerpt
 * [has_excerpt()](https://codex.wordpress.org/Function_Reference/has_excerpt)

### Has A Nav Menu Assigned
 * [has_nav_menu()](https://codex.wordpress.org/Function_Reference/has_nav_menu)

### Is Blog Installed
 * [is_blog_installed()](https://codex.wordpress.org/Function_Reference/is_blog_installed)

### Part of a Network (Multisite)
 * [is_multisite()](https://codex.wordpress.org/Function_Reference/is_multisite)
 * [is_main_site()](https://codex.wordpress.org/Function_Reference/is_main_site)
 * [is_super_admin()](https://codex.wordpress.org/Function_Reference/is_super_admin)

### An Active Plugin
 * [is_plugin_active( $path )](https://codex.wordpress.org/Function_Reference/is_plugin_active)
 * [is_plugin_inactive( $path )](https://codex.wordpress.org/Function_Reference/is_plugin_inactive)
 * [is_plugin_active_for_network( $path )](https://codex.wordpress.org/Function_Reference/is_plugin_active_for_network)
 * [is_plugin_page()](https://codex.wordpress.org/Function_Reference/is_plugin_page)

### A Child Theme
 * [is_child_theme()](https://codex.wordpress.org/Function_Reference/is_child_theme)

### Theme supports a feature
 * [current_theme_supports()](https://codex.wordpress.org/Function_Reference/current_theme_supports)

### Is Previewed in the Customizer
 * [is_customize_preview()](https://codex.wordpress.org/Function_Reference/is_customize_preview)
