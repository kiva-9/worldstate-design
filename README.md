<p align="center">
  <img src="assets/wordmark.svg" alt="WORLDSTATE — form follows meaning" width="840">
</p>

# WORLDSTATE / Design System

**Design space around meaning. Design motion around change.**

[简体中文](README.zh-CN.md) · [Agent Skill](SKILL.md) · [Changelog](CHANGELOG.md) · [Contributing](CONTRIBUTING.md)

WORLDSTATE is a cross-media design methodology and an English-first Agent Skill for creating distinctive websites, app surfaces, presentations, editorial documents, motion graphics, and videos. Instead of decorating a familiar template, it translates the relationships inside the content into spatial composition and temporal choreography.

Born from an experimental editorial design, WORLDSTATE has evolved from a web design skill into a system that travels between media. Its colors, geometry, and examples are starting points, not a mandatory aesthetic. The goal is to build a fresh visual language for the work at hand—not to make every project look like WORLDSTATE.

## What it supports

| Medium | Design approach | Included |
| --- | --- | --- |
| **Web / App** | Spatial storytelling, hybrid app/data surfaces, responsive layout, accessible interactions | Guide, CSS, offline HTML example ([Atlas](examples/web/atlas.html)), Playwright auditor ([audit_web.py](scripts/audit_web.py)) |
| **Slides** | Composition across slides, shared visual anchors, staged builds, semantic transitions, `.pptx`/HTML workflows | Guide, four-slide storyboard ([storyboard.md](examples/slides/storyboard.md)), interactive `16:9` prototype ([deck-preview.html](examples/slides/deck-preview.html)) |
| **Motion** | UI microinteractions, interruptible state transitions, kinetic typography, animated diagrams, deterministic video | Guide, motion tokens ([motion-tokens.css](assets/motion-tokens.css)), 10 temporal patterns, Motion Lab ([motion-lab.html](examples/motion/motion-lab.html)), MP4 renderer ([render_motion.py](scripts/render_motion.py)) |
| **Editorial** | Reading rhythm, typography, CSS Paged Media / Typst pagination, diagrams, visual breaks | Guide, editorial sequence ([sequence.md](examples/editorial/sequence.md)), print-ready HTML manual ([field-manual.html](examples/editorial/field-manual.html)) |

## Design language

The default palette uses Ink `#172322`, Paper `#EDE9DE`, Signal `#DCFA62`, Mist `#C2B7E2`, Ice `#BFE1E4`, and Ember `#F5A183`. A project may replace every one of these colors and still use WORLDSTATE (see the non-default palettes demonstrated in [Deck Preview](examples/slides/deck-preview.html) and [Field Manual](examples/editorial/field-manual.html)). The essential rules are:

- **Content determines form.** Boundaries, nodes, paths, scale and negative space express real relationships, not arbitrary decoration.
- **Change determines motion.** Animate the information that actually changes; keep the rest stable. Motion should clarify, connect, reveal or confirm.
- **Continuity without repetition.** Give different ideas different compositions while keeping meaningful anchors across scenes.
- **Novel visuals, familiar interactions.** Preserve readability, accessibility, predictable controls and functional integrity.
- **Make and review.** Render the real artifact, inspect the result, and revise it. A prompt or mockup is not a finished implementation.

### Spatial patterns (9)

Atlas · Rift · Resonance · Faultline · Field Notes · Constellation · Transect · Quiet Field · Horizon.

See the [spatial pattern library](patterns/spatial-patterns.md). Patterns are compositional primitives, not page templates.

### Temporal patterns (10)

Emergence · Trace · Rift · Resonance · Transform · Focus · Branch · Counterpoint · Stillness · Horizon.

See the [temporal pattern library](patterns/temporal-patterns.md). Patterns describe why a change happens, and how to convey it without losing a static or reduced-motion equivalent. UI animation and linear video use different time scales.

## Quick start

1. Copy the entire `worldstate-design/` directory (or unzip `worldstate-design-<tag>.zip` from [Releases](https://github.com/kiva-9/worldstate-design/releases)) into your Agent client's supported skills directory, or import it using that client's skill mechanism. If skills are not supported, ask the Agent to read `SKILL.md` and the linked references directly.
2. Invoke `worldstate-design` and describe the artifact and target language you want. The skill routes to the requested medium and loads only the relevant references.
3. Ask the Agent to implement, render, audit (e.g. via `scripts/audit_web.py` for Web/HTML), and deliver the real finished artifact rather than just a design brief.

The skill does not require a particular model, API key, cloud service, or bundled font. Actual artifact creation depends on the host Agent's tools. No specific Agent client integration is certified.

**Example invocation:**

> Use the worldstate-design skill to design and implement this project. Derive an independent visual concept and spatial grammar from the actual content rather than copying the examples. For animation, let meaningful state changes, pacing and relationships determine motion. Preserve readability, accessibility, functionality and static equivalents. Within the available resources, render, inspect, revise and deliver the finished artifact.

You may specify `WORLDSTATE / Web`, `WORLDSTATE / Slides`, `WORLDSTATE / Motion`, or `WORLDSTATE / Editorial`. When upgrading from `worldstate-web-design` V1, invoke V2 alone to avoid duplicated instructions.

## Try the examples

Open the following English HTML files directly in a browser; no server or network connection is needed:

- [Atlas](examples/web/atlas.html) — spatially composed editorial website using the default six-color study palette.
- [Motion Lab](examples/motion/motion-lab.html) — four scenes on a 12-second timeline, with playback, pause, scrubbing and keyframe navigation. Static by default; reduced-motion mode provides stable keyframes instead.
- [Deck Preview](examples/slides/deck-preview.html) — interactive `16:9` four-slide prototype using a non-default daylight charcoal & vermilion palette, keyboard shortcuts, speaker notes toggle, and 1-slide-per-page print CSS.
- [Field Manual](examples/editorial/field-manual.html) — print-ready editorial prototype using a non-default warm ivory & blueprint palette, linear inspection transect, and `@page` A4 pagination rules.

All diagrams illustrate abstract relationships, not measured data. The [slide storyboard](examples/slides/storyboard.md) and [editorial sequence](examples/editorial/sequence.md) are structural design specifications, while `deck-preview.html` and `field-manual.html` are browser/print HTML prototypes rather than certified `.pptx` or offset-print PDF masters.

### Export the Motion Lab to MP4

Install Python, Playwright, Chromium/Chrome, and ffmpeg with `libx264` support. Then run from the repository root:

```sh
python3 -m pip install playwright
python3 -m playwright install chromium
python3 scripts/render_motion.py --output worldstate-motion.mp4
```

The script auto-detects installed Playwright or system Chrome/Chromium, or accepts `--chromium /path/to/chromium`. Default output is a silent, 12-second, 1280×720 H.264 video at 24 fps. To change resolution and frame rate, use `--width 1920 --fps 30` (width must be divisible by 32).

The renderer samples the example's timeline deterministically. It is an example-specific renderer, not a general video engine or Remotion plugin. For other projects, choose the technology suited to the deliverable (CSS, SVG, Canvas, Remotion, Blender, or another available tool).

## Verify and audit deliverables

- **Verify the bundled examples:** With Playwright and Chrome/Chromium available, run `python3 scripts/check_examples.py` (or pass `--chromium /path/to/chromium`). It tests all four offline HTML examples across four widths (`1440`, `768`, `390`, `320` px), fragment anchors, slide & motion controls, deterministic keyframe rendering, and reduced-motion behavior.
- **Audit your own Web/HTML deliverables:** Run:
  ```sh
  python3 scripts/audit_web.py --target path/to/index.html --out-dir dist/audit --print-pdf
  ```
  It inspects horizontal overflow, broken anchors, unloaded images, page errors, reduced-motion behavior, captures screenshots at each width, and optionally exports a print PDF. See [VALIDATION.md](VALIDATION.md) for the test scope.

## Repository layout

```text
worldstate-design/
├── SKILL.md                             # English Agent entrypoint
├── README.md                            # English documentation
├── README.zh-CN.md                      # 简体中文文档
├── core/                                # Method, visual language, cross-media, binary review gate
├── patterns/                            # Spatial and temporal pattern libraries
├── mediums/
│   ├── web/guide.md
│   ├── slides/guide.md
│   ├── motion/guide.md
│   └── editorial/guide.md
├── assets/                              # Wordmark, CSS foundations and motion tokens
├── examples/
│   ├── web/atlas.html
│   ├── slides/storyboard.md
│   ├── slides/deck-preview.html
│   ├── motion/motion-lab.html
│   ├── editorial/sequence.md
│   └── editorial/field-manual.html
├── scripts/
│   ├── audit_web.py
│   ├── check_examples.py
│   └── render_motion.py
├── VALIDATION.md
├── CONTRIBUTING.md
├── CHANGELOG.md
└── LICENSE
```

## Project status

V2.1 unifies the entire Skill (`SKILL.md`, `core/`, `patterns/`, `mediums/`, `examples/`, `scripts/`) in English for broad Agent compatibility and token efficiency while keeping `README.md` and `README.zh-CN.md` synchronized as peer repository homepages. When designing deliverables, the Skill preserves whatever target language and script the user requests.

See [VALIDATION.md](VALIDATION.md) for actual verification scope and limitations. Native `.pptx` Morph animation, commercial print-production fidelity, full WCAG conformance, and import into every Agent client have not been certified. No private source document, conversation content, or personal screenshots are included.

## Contributing and license

Read [CONTRIBUTING.md](CONTRIBUTING.md) before submitting new patterns, examples, or medium-specific guidance. The repository is prepared with the [MIT license](LICENSE); third-party materials must retain their own applicable licenses.

**The goal is not to establish another universal template. It is to make every project capable of developing a language of its own.**
