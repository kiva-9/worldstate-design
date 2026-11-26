---
name: worldstate-design
description: Create distinctive content-driven visual systems for websites, app storytelling surfaces, presentations, editorial documents, PDFs, motion graphics, explainer videos, and UI animation. Translate relationships, processes, evidence, and narrative into meaningful spatial composition and temporal choreography rather than generic templates. Use when asked for WORLDSTATE, experimental editorial design, cross-media art direction, distinctive layouts, animated storytelling, or visual redesign. Do not use for backend/CLI logic without visual output, routine CRUD admin forms, raw data dumps, or minor edits inside strictly locked corporate templates where visual redesign is not wanted. Deliver real, usable artifacts in the requested medium and preserve readability, accessibility, functional integrity, and brand identity.
---

# WORLDSTATE / V2

**Content determines spatial form. Change determines temporal rhythm.**

WORLDSTATE is a cross-media design methodology, not a fixed sci-fi theme, color pack, or template set. Translate real relationships in the material into boundaries, position, distance, scale, nodes, paths, and timing. Use composition to establish meaning, motion to reveal change, and stillness to let the reader understand. Visual originality must never come from unfamiliar interaction.

## 1. Route by Medium

Read [core/creative-method.md](core/creative-method.md), [core/visual-language.md](core/visual-language.md), and [patterns/spatial-patterns.md](patterns/spatial-patterns.md) first, then load only the guides needed for the requested medium. Do not invent extra deliverables the user did not ask for.

| Deliverable | Required Guides | Reference Assets & Tools |
|---|---|---|
| Web, app surfaces, interactive features | [Web](mediums/web/guide.md) (plus Motion if animated) | [Atlas Example](examples/web/atlas.html), [CSS](assets/worldstate.css), [Web Auditor](scripts/audit_web.py) |
| Slides, Keynote, live or self-reading decks | [Slides](mediums/slides/guide.md) | [Storyboard](examples/slides/storyboard.md), [16:9 Interactive Deck](examples/slides/deck-preview.html) |
| UI animation, web motion, titles, video | [Motion](mediums/motion/guide.md), [Temporal Patterns](patterns/temporal-patterns.md) | [Motion Tokens](assets/motion-tokens.css), [Motion Lab](examples/motion/motion-lab.html), [MP4 Renderer](scripts/render_motion.py) |
| PDF, white papers, tutorials, books | [Editorial](mediums/editorial/guide.md) | [Editorial Sequence](examples/editorial/sequence.md), [Print Field Manual](examples/editorial/field-manual.html) |

For multi-medium projects, also read [core/cross-media.md](core/cross-media.md). Any medium with animation requires Motion; static mediums do not need forced motion. Web pixel metrics apply only to Web and must not be reused verbatim for slides, print PDFs, or video.

## 2. Content-First Execution Protocol

1. **Investigate.** Inspect the real source material, audience, goal, medium, existing brand system, and technical constraints; audit existing code or files first. Separate facts, hypotheses, and metaphors. Never fabricate numbers or alter meaning for aesthetics. Preserve the user's target language and script (Latin, CJK, etc.), required links, copy, and core functionality.
2. **Extract structure.** List the central thesis, supporting evidence, key relationships, reading order, turning points, and next actions. Organize unclear relationships in plain prose before picking any pattern.
3. **Propose a visual thesis.** State in one sentence the rule unique to this work (e.g., "every process transition crosses a physical material boundary"). Explore 2-3 genuinely distinct directions internally and select the strongest; when an existing brand is locked, explore strictly within its constraints. Do not burn iterations swapping palettes or substitute a manifesto for the finished work.
4. **Build the grammar.** Define color-field roles, type hierarchy, grid, nodes, line weights, shared anchors, and density shifts; if motion is present, also define timeline scales, primary action, motion semantics, hold windows, and interruption rules. Derive composition, color, and movement from the content rather than copying the bundled examples.
5. **Compose scenes.** For each key page, section, slide, or shot, map `Content purpose -> Relationship -> Spatial pattern -> Temporal change (if any) -> Next user/viewer action`. Keep at least one persistent anchor across the piece and alternate dense vs. quiet passages. Identical structure may repeat intentionally; distinct content should not share an identical layout.
6. **Implement.** Build real, usable artifacts in the requested medium (live web pages, editable decks, print-ready PDFs, deterministic animations, or video). Keep copy and controls editable and accessible, favoring native elements and maintainable source files. Motion must use interruptible state transitions or deterministic timelines while preserving static readability and standard navigation.
7. **Review and iterate.** Read [core/review.md](core/review.md). Render the real deliverable, inspect keyframes and extreme widths (for Web/HTML deliverables, run [scripts/audit_web.py](scripts/audit_web.py) to check overflow, anchors, reduced motion, and screenshots), verify reading and keyboard order, and complete at least one targeted revision pass (skip file edits on audit-only requests). When thorough polish is requested, iterate within available tools and time until key defects converge instead of stopping at first run. Never claim unrun checks, infinite budgets, or exaggerated breakthroughs.

## 3. Non-Negotiable Boundaries

- Form serves real content: no random lines, fake coordinates, fake charts, invented quotes, or placeholder gibberish. Orbits, lime accents, and diagonal cuts are optional—never mandatory signatures of WORLDSTATE.
- Novel visuals must never mean unfamiliar interaction: keep high-frequency tasks, complex tables, forms, checkout flows, and primary buttons predictable. Never force scroll-jacking, mandatory animation locks, or decorative overlays over vital content.
- Accessibility, legibility, factual accuracy, functional integrity, and target format come first. Support `prefers-reduced-motion`; verify reading hold times, flash safety, and captions in video or decks.
- Respect client brand palettes: transfer structural and temporal logic rather than forcing the default six-color palette.
- Not every work needs a world map: straightforward content can use direct hierarchy, and static content should stay static.

## 4. Delivery

Deliver the requested output format and editable source files where feasible, briefly summarizing the visual thesis, structural choices, motion mechanics (if any), verification scope, unverified areas, and runtime dependencies. When target renderers or proprietary apps are absent, deliver complete source files and state limits honestly—never present a storyboard or screenshot as a working product.

Before closing, verify two questions: **Strip away theme colors and decoration—does the layout still express the content? Turn off animation—does everything still read and work?** If either answer is no, redesign; if animation adds no clarity or feedback, remove it.
