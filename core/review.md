# Review Gate / Quality & Iteration

Never rely solely on source code, design prompts, or build logs. Render the initial build, inspect the actual output, log concrete issues, and revise. Priority order: **Facts & Functionality -> Accessibility & Legibility -> Information Hierarchy -> Spatial & Temporal Rhythm -> Craft Detail**.

## Binary Pass-Fail Gate

Verify every applicable item before final delivery; resolve any failing check prior to handoff:

- [ ] **Truth, Brand & Functionality Intact:** All copy, numbers, units, legends, links, brand assets, and core user flows work accurately without fabricated data or altered claims.
- [ ] **Non-Decorative Form Test:** Stripping away theme colors and geometric ornament leaves clear hierarchy, boundaries, and reading order; text never collides with lines, clips, or gets covered.
- [ ] **Static & Reduced-Motion Equivalence:** Animation adds clear explanatory or feedback value; disabling motion (`prefers-reduced-motion`) leaves all content readable and all flows operable.
- [ ] **Zero Overflow & Clipping Across Widths:** Desktop, tablet, and narrow mobile widths (e.g., `390px` and `320px`) show zero unintended horizontal scrolling and keep controls usable.
- [ ] **Focus, Keyboard & Contrast Baseline:** Interactive controls expose visible `:focus-visible` states, keyboard reachability, and adequate target sizes; color never acts as the sole differentiator, and contrast stays legible.
- [ ] **Real Rendered Inspection & Revision:** Inspected rendered frames/pages directly (for Web/HTML deliverables, run [audit_web.py](../scripts/audit_web.py) for multi-width screenshots, overflow, anchors, and reduced motion; for bundled examples, run [check_examples.py](../scripts/check_examples.py)) and completed at least one targeted revision pass.
- [ ] **Honest Scope Disclosure:** Final handoff states exact deliverables, checks actually executed, and unverified areas without fake numerical scores or overclaimed compliance.

## Shared Rules

- Never replace every section with oversized headings, gradients, and rounded cards—and conversely never force standard data tables into experimental geometry. Let semantics drive variation.
- Indices, coordinates, and labels must map 1:1 to real sections or data.

## Medium-Specific Checks

- **Web:** Inspect desktop, tablet, and `320-390px` mobile; test focus, keyboard navigation, anchor links, touch targets, reflow, `prefers-reduced-motion`, and non-JS/error states (`python3 scripts/audit_web.py --target <path_or_url> --out-dir <dir>`). For interactive motion, stress-test rapid re-triggering, reversal, pause, background tabs, and constrained hardware.
- **Slides:** Render every slide at target aspect ratio (convert `.pptx` via LibreOffice to PDF/PNGs and inspect page by page), checking font fallback, clipping, projection legibility, data accuracy, speaker pacing, and static/print fallbacks.
- **Editorial:** Render every page and export PDF (use `--print-pdf` with CSS Paged Media where applicable), inspecting page breaks, widows/orphans, page numbers, TOC/bookmarks, embedded fonts, and selectable text for both screen and print editions.
- **Motion:** Sample start, midpoint, action peaks, transitions, and holds, and watch full playback of rendered video; check duration, fps, framing, compression, captions, audio levels, loop seams, and color. Verify deterministic exports reproduce byte-identical keyframes. Do not export routine UI microinteractions as video.

## Minimum Delivery Disclosure

Report concrete outputs produced, verification commands/inspections run, and any failed or unverified checks. Never cite invented quality scores (such as "Design score 98/100") or declare full WCAG compliance solely from screenshot dimensions. When target renderers or desktop apps are missing from the environment, deliver complete source files and explicitly list remaining verification steps.
