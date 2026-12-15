# GitBook Downloader To HTML Converter

Save the pages of a GitBook site as HTML files on your disk.

## What it does

The script downloads one GitBook page, collects every link on that page whose `href` starts with `/` (the book's own pages), and saves each of those pages as a separate HTML file in the output folder.

## Requirements

- Python 3.8 or newer (tested on 3.10)
- `requests` and `beautifulsoup4`

## Install

```bash
git clone https://github.com/ramykatour/GitBook-Downloader-To-HTML-Converter.git
cd GitBook-Downloader-To-HTML-Converter
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install requests beautifulsoup4
```

## Usage

```bash
python convert_gitbook_to_html.py <gitbook_url> <output_directory>
```

Example:

```bash
python convert_gitbook_to_html.py https://gitbook.com/docs my-docs
```

The output folder is created if it does not exist. Files are named after the URL path with `/` replaced by `_`:

```
my-docs/
├── docs.html
├── docs_developers.html
└── docs_policies.html
```

## What to expect

- **One level only.** Only the pages linked directly from the start page are downloaded. Links inside those pages are not followed.
- **Both kinds of link are followed.** Root-relative links (`/guide/intro`) and relative ones (`intro.html`) are downloaded. Links to other sites, `#` anchors, `mailto:` and `tel:` are skipped.
- **The saved pages are not self-contained.** This is the main limit: CSS, JavaScript and images still point at the live GitBook CDN, and the links between the saved pages point back to the site, so a copy needs a network connection. It is useful for reading the text and keeping a snapshot, not as an offline mirror of the book.
- **Requests time out after 30 seconds.** A slow or unreachable page is reported and the run continues with the next link.
- **File names come from the URL path**, with `/` turned into `_` and a trailing `.html` dropped, so `/guide/intro` becomes `guide_intro.html`. If two paths would produce the same name, the second gets a `-2` suffix.

## Notes on current GitBook sites

Modern GitBook books are JavaScript applications. What this script saves is the server-rendered HTML of each page: the text and the links are there, but interactive parts such as search and collapsible navigation will not work when the files are opened locally.

## Contributing

Issues and pull requests are welcome.

## License

MIT. See [LICENSE](LICENSE).
