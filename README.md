# Clarity pattern guide

A guide for content editors using the Clarity: BC Public Service Web Theme ([bcgov/clarity-wp-theme](https://github.com/bcgov/clarity-wp-theme)).

The guide is published at https://bcgov.github.io/clarity-wp-theme-doc/

- Each page is a Markdown file in `docs/`, like `docs/cards-and-panels.md`
- Samples are HTML files in `docs/public/samples/`. They come from the guide build scripts, so do not edit them by hand
- The menu and site settings are in `docs/.vitepress/config.mts`
- Every change to `docs/` on the `main` branch rebuilds the site. See `.github/workflows/deploy.yml`

## Change some text

1. Open the page's Markdown file in `docs/`
2. Select the pencil icon
3. Make the change, then select Commit changes

## After a theme release

Rerun the guide build scripts to make new samples, then replace the files in `docs/public/samples/`.

## For developers

- To preview on your own computer: go to `docs/`, run `npm install`, then `npm run docs:dev`
- The workflow uses `npm install` because there is no lock file yet. Commit a `docs/package-lock.json`, then change the workflow to `npm ci`
- The Markdown pages were first made from the earlier guide with `vitepress.py`. Do not run it again: it replaces the pages and any edits made since
