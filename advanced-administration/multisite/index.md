---
title: "WordPress Multisite / Network"
handbook: "advanced-administration"
url: "https://developer.wordpress.org/advanced-administration/multisite/"
order: 39
depth: 0
last_modified: "October 14, 2026"
source_github: "https://github.com/WordPress/Advanced-administration-handbook/edit/main/multisite/index.md"
prev: "https://developer.wordpress.org/advanced-administration/upgrade/migrating/"
next: "https://developer.wordpress.org/advanced-administration/multisite/prepare-network/"
---
# WordPress Multisite / Network

WordPress Multisite is a feature of WordPress that enables you to create several
instances of WordPress managed within one installation. You need to have rewrites
enabled to use multisite. Check the [server requirements](prepare-network.md#server-requirements)
for details.

One can use a multisite for a variety of purposes. Multisite is, for example, used
by business sites that share some resources, such as the theme or plugins, and have
different content for their regions.

The content in a Multisite has its own unique tables in the database, only the user
table is shared between the instances.

You can create a multisite that works with subdirectories (“path-based”) or use
domains or subdomains (“domain-based”). For how to map the domains, see [WordPress Multisite Domain Mapping](domain-mapping.md)
