# Build scripts for the Clarity pattern guide

These scripts make the guide's samples, pages and Copilot version from a copy of the Clarity theme ([bcgov/clarity-wp-theme](https://github.com/bcgov/clarity-wp-theme)). The published guide lives in this repository's `docs` folder.

## What you need

- Python 3.10 or later, with Beautiful Soup (`pip install beautifulsoup4`)
- PHP 8 on the command line. The samples are made by running the theme's own pattern code
- Git
- A copy of the theme repository, checked out at the release you are documenting

The scripts are tested on Linux. They should also work on macOS. On Windows, use WSL.

## Update the guide after a theme release

1. Get the latest theme, and the latest copy of this repository
2. Check the guide impact checklist in the guide's For developers page. Update the script source for anything that changed
3. If anyone edited pages on GitHub, bring those edits into the script source too. A rebuild rewrites every page, so edits made only on GitHub are lost
4. From this folder, run:

   ```
   ./update_guide.sh PATH_TO_THEME
   ```

   It makes the samples, checks the guide, and writes the pages to `out/` in this folder
5. Compare `out/docs` with the repository's `docs` folder. Copy across the changed pages, samples (`docs/public/samples/`) and theme files (`docs/public/theme/`)
6. Commit the changes and open a pull request. The site updates when it's merged

`out/clarity-pattern-guide-for-copilot.md` is the single-file version for Copilot.

## Where the guide's text lives

| File | What it holds |
| --- | --- |
| `guide.html` | The page shell, the home page and most pattern entries |
| `section_cards.py`, `section_more.py` | The other pattern entries |
| `pageparts.py` | Page parts: page types, page settings, Navigation cards, guides |
| `editing.py` | Editing content and Troubleshooting |
| `refs.py` | Editor basics, Keep patterns working, Heading levels |
| `intro.py` | About Clarity and this guide |
| `devs.py` | For developers |
| `snippets.py` | Shared building blocks, like the steps for adding a pattern |
| `namemap.json` | Inserter names, files, classes and Add buttons for each pattern |
| `icon_topics.json` | The order of icon groups on the Icons page |

## What each script does

| Script | What it does |
| --- | --- |
| `make_pages.py` | Makes the full-page samples, like the Navigation cards styles |
| `assemble.py` | Puts the sections written in the Python files into `guide.html` |
| `transform.py` | Adds the menu, links and search, and writes `guide.final.html` |
| `build.py` | Renders every pattern sample with `render_patterns.php` and writes the guide to `site/` |
| `check_guide.py` | Checks for broken links, duplicate IDs and style rules. Stops the update if links or IDs are broken |
| `vitepress.py` | Writes the Markdown pages for the published site. It keeps `docs/package-lock.json`, and only writes a README if there is none |
| `copilot.py` | Writes the single-file version for Copilot |
| `update_guide.sh` | Runs all of the above in order |

`site/`, `out/`, `guide.final.html` and `page_samples/` are made by the scripts. Do not edit them by hand.
