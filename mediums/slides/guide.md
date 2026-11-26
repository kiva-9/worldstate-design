# Slides / Spatial Narrative Across Decks

## Confirm Delivery Mode First

- **Live talk deck:** One core claim per slide; move supporting evidence and prose into speaker notes or appendix slides.
- **Self-reading deck:** Include sufficient self-contained context and split dense concepts across additional slides without relying on live narration.
- Default to `16:9` unless brand guidelines or projection specs require another ratio; respect existing corporate templates and distinguish clearly between editable `.pptx`/Keynote files and static PDF/image previews.

## Visual Grammar

- Establish spatial continuity across the deck using shared boundary lines, margins, running indices, and persistent axis coordinates. Keep one primary focal region per slide; allow occasional single-statement pause slides.
- Use Faultline layouts to contrast two states, Transect for sequential steps, Constellation for genuine non-linear ties, and Quiet Field for conclusions—never force unrelated bullet points into decorative star maps.
- Consecutive slides should feel like different camera stations within one coherent world rather than stamps of a single template. Track moving objects across frames using shared positions and consistent section tags.
- For `16:9` live presentations, start around `32-48pt` headings and `22-28pt` body copy with `5-8%` safe margins, adjusting for real room projection distance; self-reading decks may carry denser prose without shrinking into micro-type.
- Prefer native editable text boxes, shapes, and charts; when complex SVGs or raster figures are required, verify target slide-app rendering and preserve editable source files instead of exporting flat whole-slide bitmaps.

## Slide Motion

Use build steps to reveal logic incrementally and shared-element transitions (Morph / Magic Move when natively supported by the target tool) to show how one subject transforms. Preserve anchor names, coordinates, and z-order across adjacent slides while holding surrounding elements still; reject spinning entrances, random transitions, and line-by-line bounce animations.

- Design `2-4` complete static keyframes from real content before animating. Match trigger cadence (click-driven, speaker-paced, or timed) to the presentation context.
- Test transition timings around `250-700ms` (or `0.6-1.5s` for multi-step diagrams) and hold text long enough to read before advancing.
- Every deck must maintain a full static fallback via stepped slides or complete static summaries. Never claim native Morph transitions if your pipeline could not verify them inside the target presentation software.
- For linear video exports of slide narratives, also follow [Motion](../motion/guide.md).

## Engineering & Review Pipeline

- **Editable `.pptx` generation (preferred for decks):** Build programmatically with `pptxgenjs` (Node.js) or `python-pptx` (Python) on a shared `16:9` grid (`13.333" x 7.5"` or `10" x 5.625"`), locking persistent anchor coordinates `(x, y)` across slides, using native editable shapes/text, and writing context into speaker notes.
- **Browser / HTML decks (ideal for shareable web previews and PDF handouts):** Follow [deck-preview.html](../../examples/slides/deck-preview.html) with Previous/Next buttons, keyboard arrows, slide index tabs, toggleable speaker notes, instant `prefers-reduced-motion` switching, and `@media print` 1-slide-per-page layout.
- **Page-by-page rendered review:** Convert generated `.pptx` files via LibreOffice (`soffice --headless --convert-to pdf deck.pptx && pdftoppm -png -r 150 deck.pdf slide`) and inspect every slide for font fallback shifts, text clipping, safe-margin violations, and label collisions; for HTML decks, run [audit_web.py](../../scripts/audit_web.py) with `--print-pdf`.

Confirm target software support upfront and inspect every exported page for reading distance, hierarchy, clipping, and static fallback. Examples: [Four-Slide Storyboard](../../examples/slides/storyboard.md) and [16:9 Interactive Deck](../../examples/slides/deck-preview.html).
