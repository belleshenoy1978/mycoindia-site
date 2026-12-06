# www.mycoindia.org

Static website of **MycoIndia – Journal of Indian Fungi**, built with `build.py` and published by GitHub Pages
(`.github/workflows/pages.yml` builds on every push to `main`).

| What | Where |
|---|---|
| Articles (metadata) | `data/articles.json` |
| Article PDFs (version of record) | `pdf/mycoindia-YYYY-NN.pdf` |
| Full text shown on article pages | `data/fulltext/<id>.html`, made by `python tools/pdf_fulltext.py <id>` (needs `pymupdf pillow`) |
| Journal pages (about, guidelines, board, contact, news) | `data/pages/*.html` |
| Logo, styles, scripts | `assets/` |

Add an article: put the PDF in `pdf/`, add its record to `data/articles.json`, run `python tools/pdf_fulltext.py <id>`,
check the result, then `python build.py` to preview (`python -m http.server -d site`) and push.

`source/` keeps the pages saved from the old Google Site (one-time import with `tools/import_google_sites.py`).
