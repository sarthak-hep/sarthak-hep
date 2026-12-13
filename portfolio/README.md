# Publications and research

[Read the bibliography](../docs/publications.md) · [Research portfolio](https://github.com/sarthak-hep/PhD-Upgrade/blob/main/PORTFOLIO.md)

The co-author map draws a line between two authors if they appear together on a listed work. Each publication contributes once, including papers that have both a DOI and an arXiv record. The signed solo article appears in the bibliography only. The map and year-by-year layout take inspiration from [Andreas Schachner’s publications page](https://andreasschachner.github.io/publications/).

## Updating the list

Edit `works.json` in publication order within each year. Preserve published author order. Add new authors and their coordinates for both screen sizes to `PEOPLE` in `figures.py`. The legend distinguishes one joint work from two. Revisit the key and circle sizes when a third joint work is added.

With this repository, `PhD-Upgrade` and `Group-Theory-by-Mathematica-` checked out as sibling directories, run the following from this repository using Python 3 and Pandoc.

```sh
python3 portfolio/build.py
```

For GitHub Pages, supply `--url` with the live base URL including its trailing slash. Without a URL, Markdown links to the downloadable HTML page. The build updates the profile, the bibliography in `PhD-Upgrade/PORTFOLIO.md`, the native author index and maps, and the standalone page in `docs/index.html`. Inspect both repositories before committing. Research text and the four figures are embedded during the build. The interactive page has no external script or font dependencies.

## Winter palette

| Role | Colour | Usage |
| --- | --- | --- |
| Primary | Pine `#27363F` | Headings, body text and data marks |
| Secondary | Berry `#6B212C` | Links, selections and highlighted results |
| Tertiary | Branch `#685652` | Dates, venues and captions |
| Surface | Snowflake `#DCE0E8` | Figure backgrounds |
| Guide | Mist `#8EA1AE` | Axes and fine grid lines |
| Divider | Frosty Silver `#BEB3AC` | Publication rules and secondary fills |

GitHub renders Markdown in the reader’s own theme. The HTML view applies these roles to typography and links as well as the diagrams. The Hopf fibration uses intermediate shades to distinguish neighbouring curves.
