# Web / Interactive Narrative

Preserve standard web ergonomics. Audit existing frameworks, components, brand constraints, business flows, and accessibility rules before designing; apply experimental spatial composition only where narrative belongs, keeping normal document scroll and avoiding horizontal world-map replacements for routine site navigation.

## Structure & Implementation

- Make the opening viewport state what the product/story is, who it serves, and the concrete next action—not necessarily giant headline + dual buttons, but always real orientation and utility.
- Author semantic HTML in true reading order first, then apply CSS Grid, Flex, and SVG for desktop spatial choreography so mobile collapses naturally instead of shrinking desktop canvases.
- Tie sections together with logical grids, persistent indices, or running headers; prefer crisp SVGs with real HTML text (mark purely decorative SVGs `aria-hidden="true"`, provide text alternatives for informational figures). Decorative layers must never trap focus, intercept clicks, or cover live prose.
- Implement in native CSS/HTML by default; match existing project stacks in production codebases and introduce SVG/Canvas/WebGL or heavy animation libraries only when technically justified.
- Spatial map navigation must always pair with standard links or a list index; preserve browser back/forward, find-in-page, text selection, keyboard focus, and touch ergonomics.
- Treat [worldstate.css](../../assets/worldstate.css) as an optional foundation rather than overriding an existing app stylesheet; open [Atlas](../../examples/web/atlas.html) offline to inspect a reference build.

## Hybrid App & Data Surfaces

When a project pairs brand storytelling with operational product screens (dashboards, consoles, documentation portals, data tables, or checkout), maintain clean zone separation:

- **Zone boundaries:** Use WORLDSTATE spatial grammar for heroes, product explainers, release showcases, and onboarding tours; switch cleanly to high-density predictable layouts (stable navigation rails, clear filters, standard tables, conventional forms) inside high-frequency workspaces rather than tilting app panels.
- **Honest data visualization:** Operational charts require true axes, units, legends, and aligned numbers (`font-variant-numeric: tabular-nums`)—never disguise decorative SVG waves or contours as telemetry or KPIs.
- **Workspace typography & density:** Use crisp sans-serif and monospace (`13-15px`) for dense UI tables, controls, and status metadata; reserve high-line-height serif prose for long-form reading zones.
- **Restrained continuity:** Connect storytelling pages and operational surfaces through shared color roles, `1px` structural hairlines, coordinate metadata, and disciplined feedback timings ([motion-tokens.css](../../assets/motion-tokens.css)) rather than heavy theatrical transitions.

## Motion & Delivery Audit

Read [Motion](../motion/guide.md). Favor `transform`, `opacity`, and bounded color transitions for short feedback; reserve FLIP, shared-element, or SVG path transitions for meaningful continuity. Never hide normal document sections behind scroll triggers before JS runs, keep content readable under `prefers-reduced-motion`, make looping motion pausable, and avoid continuous layout thrashing.

Before handoff, run `python3 scripts/audit_web.py --target <path_or_url> --out-dir <dir>` to capture multi-width screenshots and check horizontal overflow, fragment anchors, image loading, and reduced-motion behavior. See [Visual Language](../../core/visual-language.md) and [Review Gate](../../core/review.md) for full targets.
