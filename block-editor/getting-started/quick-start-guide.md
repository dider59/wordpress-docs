---
title: "Quick Start Guide"
handbook: "block-editor"
url: "https://developer.wordpress.org/block-editor/getting-started/quick-start-guide/"
order: 7
depth: 1
last_modified: "November 11, 2026"
source_github: "https://github.com/WordPress/gutenberg/edit/trunk/docs/getting-started/quick-start-guide.md"
prev: "https://developer.wordpress.org/block-editor/getting-started/devenv/get-started-with-wp-scripts/"
next: "https://developer.wordpress.org/block-editor/getting-started/tutorial/"
---
# Quick Start Guide

This guide is designed to demonstrate the basic principles of block development
in WordPress using a hands-on approach. Following the steps below, you will create
a custom block plugin that uses modern JavaScript (ESNext and JSX) in a matter of
minutes. The example block displays the copyright symbol (©) and the current year,
the perfect addition to any website’s footer. You can see these steps in action
through this short video demonstration.

## Scaffold the block plugin
Start by ensuring you have Node.js and `npm` installed on your computer. Review
the [Node.js development environment](devenv/nodejs-development-environment.md)
guide if not.

Next, use the [`@wordpress/create-block`](../reference-guides/packages/packages-create-block/index.md)
package and the [`@wordpress/create-block-tutorial-template`](../reference-guides/packages/packages-create-block-tutorial-template.md)
template to scaffold the complete “Copyright Date Block” plugin.

 You can use `create-block` to scaffold a block just about anywhere and then use
[`wp-env`](devenv/get-started-with-wp-env.md)
inside the generated plugin folder. This will create a local WordPress development
environment with your new block plugin installed and activated.
 If you already have your own [local WordPress development environment](devenv/index.md#local-wordpress-environment),
navigate to the `plugins/` folder using the terminal.

Choose the folder where you want to create the plugin, and then execute the following
command in the terminal from within that folder:

```sh
npx @wordpress/create-block copyright-date-block --template @wordpress/create-block-tutorial-template
```

The `slug` provided (`copyright-date-block`) defines the folder name for the scaffolded
plugin and the internal block name.

Navigate to the Plugins page of your local WordPress installation and activate the
“Copyright Date Block” plugin. The example block will then be available in the Editor.

## Basic usage
With the plugin activated, you can explore how the block works. Use the following
command to move into the newly created plugin folder and start the development process.

```sh
cd copyright-date-block && npm start
```

When `create-block` scaffolds the block, it installs `wp-scripts` and adds the most
common scripts to the block’s `package.json` file. Refer to the [Get started with wp-scripts](devenv/get-started-with-wp-scripts.md)
article for an introduction to this package.

The `npm start` command will start a development server and watch for changes in
the block’s code, rebuilding the block whenever modifications are made.

When you are finished making changes, run the `npm run build` command. This optimizes
the block code and makes it production-ready.

## View the block in action
You can use any local WordPress development environment to test your new block,
but the scaffolded plugin includes configuration for `wp-env`. You must have a Docker
runtime, such as [Colima](https://github.com/abiosoft/colima) or [Docker Desktop](https://www.docker.com/products/docker-desktop),
already installed and running on your machine, but if you do, run the `npm run env start`
command.

Once the script finishes running, you can access the local environment at: `http://localhost:8888`.
Log into the WordPress dashboard using username `admin` and password `password`.
The plugin will already be installed and activated. Open the Editor or Site Editor,
and insert the Copyright Date Block as you would any other block.

Visit the [Getting started](devenv/get-started-with-wp-env.md)
guide to learn more about `wp-env`.

## Additional resources
 * [Get started with create-block](devenv/get-started-with-create-block.md)
 * [Get started with wp-scripts](devenv/get-started-with-wp-scripts.md)
 * [Get started with wp-env](devenv/get-started-with-wp-env.md)
