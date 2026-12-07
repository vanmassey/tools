# tools

A growing shelf of small, single-purpose browser tools. Each page is a standalone HTML file; the landing page is rebuilt from each tool's `<title>` and description metadata.

## Quick start

Open [`index.html`](index.html) in a browser, or visit <https://vanmassey.github.io/tools/>. Tools have no external dependencies.

To add a tool, drop a self-contained `.html` file in this repository with a `<title>` and `<meta name="description" content="…">`, then run:

```sh
python build_index.py
python -m unittest discover -s tests -v
```

GitHub Actions runs the tests, rebuilds the index, and publishes the site on every push to `main`.

## Examples

- **Week progress** shows how far today, this week, month, and year have elapsed.
- **Seam cutter** places horizontal or vertical guides on a local image and downloads the resulting slices.
- **Contrast check** calculates WCAG contrast between two colors.
- **Epoch** converts Unix timestamps and local dates.
- **Aspect** calculates image dimensions for common aspect ratios.
- **Count** reports words, characters, and lines in text locally.

## Limits

- The index builder reads simple HTML metadata; every tool page needs a non-empty title and description.
- `index.html` is generated and excluded from its own listing.
- Pages run in the browser. Features that read files do so locally and depend on browser memory and file-download behavior.
- The tools are intentionally small; they are not a substitute for full editors or image-processing suites.

## Tests

Uses Python's standard library `unittest`; no install step is needed. Tests cover metadata discovery, generated links, HTML escaping, empty listings, and missing metadata. GitHub Actions runs the same tests before publishing.
