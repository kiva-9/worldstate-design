# Editorial / Reading Space & Pagination

For art books, long-form reports, white papers, illustrated guides, and print or screen PDFs. Content and evidence come first; only abridge source copy with authorization. Vary page compositions around content shifts rather than forcing fixed templates, and prioritize sustained reading and retrieval over visual spectacle.

## Typography & Reading Space

- Confirm target dimensions, orientation, screen vs. print medium, margins, bleed, and binding allowances first. Landscape spreads suit digital reading and spatial monographs; use portrait formats (A4/Letter) when standard office printing, mobile reading, or industry conventions call for them. Add bleed, CMYK profiles, and crop marks only for true print production.
- Keep grid baselines, column measure, and running headers steady. Aim for ~55-75 characters per line in Latin prose (or ~25-38 characters in CJK long-form columns) and test body copy around `10-12pt` for print/A4, ensuring digital spreads remain comfortable at normal zoom. Never force body prose inside angled clip paths.
- A table of contents may double as a spatial map, provided clear text entries, page numbers, and working links remain. Alternate chapter openers, transition pages, quiet reading columns, and diagram spreads; keep running headers and section tags reliable.
- Multi-page spreads may share an axis, while every single page must preserve clean reading order on its own (screen PDFs do not assume side-by-side spread viewing by default). Diagrams must clarify relationships without fabricating telemetry.
- Preserve real selectable text, compliant embedded fonts, PDF outline bookmarks, and live internal links; prevent orphans, widows, clipped captions, and accidental blank pages. Where strict accessibility compliance is required, explicitly verify PDF tag trees and reading order rather than assuming visual inspection suffices.
- Printed pages never play timeline animations. Temporal rhythm comes from page turns, recurring coordinates, cross-page anchors, quiet spreads, and compositional contrast.

## Engineering & PDF Pipeline

- **HTML + CSS Paged Media -> PDF (ideal for modern white papers, technical manuals, and dual screen/print editions):** Control pagination cleanly using `@page` (e.g. `@page { size: A4; margin: 18mm 16mm; }`), `@media print`, `break-inside: avoid`, `break-after: avoid`, and `orphans: 3; widows: 3;`, then export via Chromium Headless (`page.pdf(print_background=True, prefer_css_page_size=True)` or `python3 scripts/audit_web.py --target <file.html> --print-pdf --out-dir <dir>`) or WeasyPrint.
- **Typst / LaTeX (preferred for multi-chapter books, academic manuscripts, and strict pagination):** When Typst is available, use it for deterministic running headers/footers, TOC/outline generation, cross-references, and math; use LaTeX when publisher templates or legacy macro packages dictate it.
- **Page-by-page PDF inspection loop:** Rasterize exported PDFs (`pdftoppm -png -r 150 out.pdf page`) and inspect every page for chapter openings, split tables/figures, header collisions, and orphan lines; verify selectable text (`pdftotext out.pdf -`) and internal link destinations.

Examples: [Editorial Sequence](../../examples/editorial/sequence.md) and [Print-Ready Field Manual](../../examples/editorial/field-manual.html) (demonstrating a non-default warm paper & blueprint palette). Render and inspect every page before final delivery.
