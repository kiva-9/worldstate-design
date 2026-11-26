# WORLDSTATE Visual Language

The original geometry and typographic logic came from the landscape WORLDSTATE art book. The default hex values below originate there, while web type scales, responsiveness, and interaction rules were added for digital surfaces. Every parameter here is an adaptable starting point, never a rigid rule.

## 1. Color Fields: Terrain, Surface, and Events

| Token | HEX | Role |
|---|---|---|
| Ink | `#172322` | Deep pine-black for dark worlds, primary dark backgrounds, text, and rules |
| Paper | `#EDE9DE` | Warm mineral paper for primary long-form reading zones |
| Signal | `#DCFA62` | High-visibility chartreuse for coordinates, nodes, and key calls to action |
| Mist | `#C2B7E2` | Soft lavender for abstraction, reflection, connection, and transitions |
| Ice | `#BFE1E4` | Pale ice blue for open fields, data contexts, and flow |
| Ember | `#F5A183` | Coral ember for turning points, human experience, friction, or boundaries |
| Line on paper | `#546662` | Structural borders and grid lines on light fields (not default body text) |
| Line on ink | `#9CB1A5` | Hairline rules and secondary metadata on dark fields |

Usage: pair Ink and Paper as alternating ground worlds. Treat accent colors as a terrain field, boundary, or event—not repetitive card chrome. Color blocks may cut across grid columns without obscuring text. On Paper, keep Signal strictly for small marks or high-contrast controls with Ink labels, never low-contrast body copy. Pick one or two accents per view rather than forcing all six colors onto every screen, and assign color roles from project meaning rather than generic color psychology.

Avoid gratuitous large gradients, neon glow, glassmorphism, heavy drop shadows, and low-contrast copy over saturated backgrounds. Use lighting or gradients only when justified by content.

### Palette Translation Examples

To avoid locking projects into Ink + Signal, here are two complete non-default palettes that implement WORLDSTATE grammar without ellipses or orbital diagrams:

| Theme Direction | Grounds & Text | Primary & Secondary Accents | Rules & Reference Example |
|---|---|---|---|
| **Editorial Field Manual (Warm Paper & Blueprint)** | Paper `#FAF8F4` · Slate Ink `#1C2430` · Quiet Stone `#EDE8DF` | Terracotta `#B84A27` · Blueprint Blue `#2B5B7C` | Hairline `#D5CEC2` · [field-manual.html](../examples/editorial/field-manual.html) |
| **Daylight Deck (Charcoal & Vermilion)** | Stage `#F6F5F0` · Charcoal `#141413` · Sand `#EAE6DC` | Vermilion `#D94E28` · Cobalt `#2D4D8A` | Hairline `#CBC6BA` · [deck-preview.html](../examples/slides/deck-preview.html) |

## 2. Typography: Three Information Tiers

- **Structural display:** Clean sans-serif with clear weight (`system-ui`, or appropriate system stacks such as `Noto Sans SC` / `PingFang SC` / `Microsoft YaHei` when delivering CJK content). Hero display scales cleanly around `clamp(2.4rem, 6vw, 6rem)`, with secondary headings sized to content and container.
- **Long-form reading:** Legible serif (`Georgia` or brand serif; `Noto Serif SC` / `Songti SC` / `STSong` for CJK prose). Body size around `16-18px` with `1.75-1.9` line height and comfortable measure (~55-75 characters in Latin, ~25-38 characters in CJK). Functional UI views may use sans-serif throughout for consistency.
- **Coordinates & metadata:** `ui-monospace`, `SFMono-Regular`, `Menlo`, `Consolas`, monospace around `11-13px` with generous tracking for chapters, indices, categories, and state markers. Keep tracking modest on CJK labels. Metadata never replaces real headings or clear prose.

Keep font families disciplined across the three tiers. Never bundle or hotlink unlicensed fonts; rely on compliant system fallbacks or licensed project fonts. Avoid setting all copy in ultra-thin weights.

## 3. Spatial & Reading Rhythm

- Start desktop web layouts on a 12-column logical grid (7:5, 8:4, 5:2:5, or 4:8 splits) with `clamp(1.25rem, 5vw, 6rem)` gutters, reflowing to 1 or 2 clean columns on mobile.
- Give each chapter a clear spatial protagonist: a solid field, a rift, a path, a diagonal seam, or calm negative space. Asymmetry still requires alignment along shared baselines, edges, axes, or column tracks.
- Alternate high and low density, dark and light fields, and full-bleed vs. narrow-measure reading blocks. Sections do not need fixed viewport heights that crush text.
- Pull truly pivotal sentences out into cross-column callouts, boundary annotations, or path endpoints—never repeat every paragraph as a giant pull-quote.
- Negative space represents distance, pause, separation, or the unknown. Never pad mobile views with multi-screen empty voids just to mimic print spreads.

## 4. Semantic Mapping for Geometry

| Content Relationship | Recommended Visual Form |
|---|---|
| Scope, limits, transformation, crossing | Diagonal seam, clipped background field, rift |
| Connection between two distinct subjects | Dual-center contours, intersecting lanes, spaced nodes |
| Growth, progression, evolution | Graduated curves, branching trajectories, open endings |
| Taxonomy, direction, exploration map | Node topology with explicit text labels and index paths |
| Opposing or complementary values | Split fields, shared seam channel, opposing text anchors |
| Choice, opportunity, unknown | Unclosed contours, dashed trajectories extending to edge, quiet void |
| Process and measured data | True timelines, flow diagrams, labeled charts; never fake measurements with decorative curves |

Prefer crisp SVG paths, circles, contours, and CSS clipping with `1-1.5px` structural lines and clear node highlights. Every geometric figure should have a one-sentence explanation of what it communicates. Mark purely decorative SVGs `aria-hidden="true"` and provide text equivalents for informational diagrams. Keep important text as real selectable HTML, never rasterized images.

## 5. Interaction & Motion

Reliable navigation, semantic links, browser back/forward history, keyboard focus, standard scrolling, text selection, and find-in-page take priority over immersive gimmicks. Spatial maps work well as secondary navigation alongside a normal document index. Clickable elements must never rely on color alone.

Use `120-220ms` micro-feedback and `180-400ms` transitions as starting points when motion aids orientation, comparison, or state tracking. Always honor `prefers-reduced-motion` and allow pause/stop controls. Reject forced scroll-snapping, infinite flashing, gratuitous parallax, drag-only access, or input locks waiting on animations.

Target practical WCAG 2.2 AA baselines: `4.5:1` contrast for normal text, `3:1` for large text and essential non-text controls, visible `:focus-visible` indicators, proper heading hierarchy, interactive targets >= `24 CSS px` (`44px` recommended) with spacing, and zero page-level horizontal overflow at `320 CSS px` (allow local scrolling for genuinely 2D tables or charts). Verify compliance against the rendered output.

## 6. Never Turn WORLDSTATE into Another Template

Not every page needs orbital ellipses, chartreuse highlights, oversized numerals, diagonal slices, or `FIELD NOTES / 01` badges. Indices must correspond to real sections. Avoid collapsing prose into endless identical cards, three-column generic feature boxes, pill-badge KPIs, fabricated metrics, or vague CTAs. Data-dense operational apps are an explicit exception—keep efficient tables and controls intact.

## Cross-Media Note (V2)

These pixel sizes, breakpoints, and CSS tokens are Web starting points. Slides, PDFs, and video must recalibrate type scale, stroke width, safe areas, frame dimensions, and pacing for viewing distance and format. Palette and node semantics transfer across mediums; ratios must always be re-tested. See [Motion](../mediums/motion/guide.md) and [Cross-Media Strategy](cross-media.md).
