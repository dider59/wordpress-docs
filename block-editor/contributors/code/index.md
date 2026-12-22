---
title: "Code Contributions"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/contributors/code/"
order: 548
depth: 1
last_modified: "December 21, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/docs/contributors/code/README.md"
prev: "https://developer.wordpress.org/block-editor/contributors/"
next: "https://developer.wordpress.org/block-editor/contributors/code/getting-started-with-code-contribution/"
---
# Code Contributions

A guide on how to get started contributing code to the Gutenberg project.

## Discussions
The [Make WordPress Core blog](https://make.wordpress.org/core/) is the primary
spot for the latest information around WordPress development, including announcements,
product goals, meeting notes, meeting agendas, and more.

Development discussions take place in real-time in the `#core-editor` and `#core-js`
channels in [Make WordPress Slack](https://make.wordpress.org/chat) (registration
required).

## Development Hub
The Gutenberg project uses GitHub to manage code and track issues. The main repository
is at: [https://github.com/WordPress/gutenberg](https://github.com/WordPress/gutenberg).

Browse [the issues list](https://github.com/wordpress/gutenberg/issues) to find
issues to work on. The [good first issue](https://github.com/wordpress/gutenberg/issues?q=is%3Aopen+is%3Aissue+label%3A%22Good+First+Issue%22)
and [good first review](https://github.com/WordPress/gutenberg/pulls?q=is%3Aopen+is%3Apr+label%3A%22Good+First+Review%22)
labels are good starting points.

## Contributor resources
 * [Getting Started](getting-started-with-code-contribution.md)
   documents getting your development environment setup, this includes your test
   site and developer tools suggestions.
 * [Git Workflow](git-workflow.md)
   documents the git process for deploying changes using pull requests.
 * [Coding Guidelines](coding-guidelines.md)
   outline additional patterns and conventions used in the Gutenberg project.
 * [Testing Overview](testing-overview/index.md)
   for PHP and JavaScript development in Gutenberg.
 * [Accessibility Testing](../accessibility-testing.md)
   documents the process of testing accessibility in Gutenberg.
 * [Managing Packages](managing-packages.md)
   documents the process for managing the npm packages.
 * [Testing Published Packages Across WordPress Versions](package-runtime-compatibility.md)
   explains how to test package bundles that load dependencies from WordPress.
 * [Workspace Development](workspace-development.md)
   explains how to create and work with internal workspaces under `tools/` and `test/`,
   and why dependencies belong in a workspace rather than at the repo root.
 * [Agents and Skills](agents-and-skills.md)
   explains how instructions for AI coding agents (`AGENTS.md` files and `.agents/skills/`)
   are organized, and what to consider before adding more.
 * [Gutenberg Release Process](release/index.md)
   – a checklist for the different types of releases for the Gutenberg project.
