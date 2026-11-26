<p align="center">
  <img src="assets/wordmark.svg" alt="WORLDSTATE — form follows meaning" width="840">
</p>

# WORLDSTATE / Design System

**Design space around meaning. Design motion around change.**

[简体中文](README.zh-CN.md) · [Agent Skill](SKILL.md) · [Changelog](CHANGELOG.md) · [Contributing](CONTRIBUTING.md)

WORLDSTATE is a cross-media design methodology and an Agent Skill for creating distinctive websites, presentations, editorial documents, motion graphics, and videos. Instead of decorating a familiar template, it translates the relationships inside the content into spatial composition and temporal choreography.

Born from an experimental editorial design, WORLDSTATE has evolved from a web design skill into a system that can travel between media. Its colors, geometry, and examples are starting points, not a mandatory aesthetic. The point is to create a new visual language for the work at hand, not to make everything look like WORLDSTATE.

## What it supports

| Medium | Design approach | Included |
| --- | --- | --- |
| **Web / App** | Spatial storytelling, navigation, responsive layout, accessible interactions | Guide, CSS, offline HTML example |
| **Slides** | Composition across slides, shared visual anchors, staged reveals, meaningful transitions | Guide and four-slide storyboard |
| **Motion** | UI microinteractions, state transitions, kinetic typography, animated diagrams, video storytelling | Guide, timing tokens, ten temporal patterns, interactive Motion Lab and MP4 renderer |
| **Editorial** | Reading rhythm, typography, pagination, diagrams, chapters and visual breaks | Guide and editorial sequence example |

## Design language

The default palette uses Ink `#172322`, Paper `#EDE9DE`, Signal `#DCFA62`, Mist `#C2B7E2`, Ice `#BFE1E4`, and Ember `#F5A183`. A project may replace every one of these colors and still use WORLDSTATE. The essential rules are:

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

1. Copy the entire `worldstate-design/` directory into your Agent client's supported skills directory, or import it using that client's skill mechanism. If skills are not supported, ask the Agent to read `SKILL.md` and the linked references directly.
2. Invoke `worldstate-design` and tell the Agent which artifact you want. The skill routes to the appropriate medium and only loads the relevant references.
3. Ask the Agent to implement and render the deliverable, not merely write a design brief.

The skill does not require a particular model, API key, cloud service, or bundled font. Actual artifact creation depends on the host Agent's tools. No specific Agent client integration is certified.

**Example invocation:**

> Use the worldstate-design skill to design and implement this project. Derive an independent visual concept and spatial grammar from the actual content rather than copying the examples. For animation, let meaningful state changes, pacing and relationships determine motion. Preserve readability, accessibility, functionality and static equivalents. Within the available resources, render, inspect, revise and deliver the finished artifact.

You may specify `WORLDSTATE / Web`, `WORLDSTATE / Slides`, `WORLDSTATE / Motion`, or `WORLDSTATE / Editorial`. When upgrading from `worldstate-web-design` V1, invoke V2 alone to avoid duplicated instructions.

## Try the examples

Open the following HTML files directly in a browser; no server or network connection is needed.

- [Atlas](examples/web/atlas.html) — a spatially composed editorial website.
- [Motion Lab](examples/motion/motion-lab.html) — four scenes on a 12-second timeline, with playback, pause, scrubbing and keyframe navigation. Continuous motion is off by default. Reduced-motion mode provides stable keyframes instead.

The HTML examples currently include Chinese copy. They illustrate abstract relationships, not measured data. The [slide storyboard](examples/slides/storyboard.md) and [editorial sequence](examples/editorial/sequence.md) are design examples, not finished PPTX or PDF files.

### Export the Motion Lab to MP4

Install Python, Playwright, Chromium, and ffmpeg with `libx264` support. Then run from the repository root:

```sh
python -m pip install playwright
python -m playwright install chromium
python scripts/render_motion.py --output worldstate-motion.mp4
```

For an existing system Chromium, add `--chromium /path/to/chromium`. The default output is a silent, 12-second, 1280×720 H.264 video at 24 fps. To change the resolution and frame rate, use `--width 1920 --fps 30`. Width must be divisible by 32. Install an appropriate system CJK font for the bundled Chinese example; the project does not redistribute fonts.

The script samples the example's timeline deterministically. It is an example-specific renderer, not a general video engine or Remotion plugin. For other projects, choose the technology suited to the deliverable (CSS, SVG, Canvas, Remotion, Blender, or another available tool).

## Verify the examples

With Playwright and Chromium installed, run `python scripts/check_examples.py` (or add `--chromium /path/to/chromium`). It checks layout at four widths, navigation, motion controls, a repeatable keyframe and reduced-motion behavior. See [VALIDATION.md](VALIDATION.md) for the test scope.

## Repository layout

```text
worldstate-design/
├── SKILL.md                       # Agent entrypoint
├── README.md                      # English documentation
├── README.zh-CN.md                # 简体中文文档
├── core/                          # Method, visual grammar, cross-media, review
├── patterns/                      # Spatial and temporal pattern libraries
├── mediums/
│   ├── web/guide.md
│   ├── slides/guide.md
│   ├── motion/guide.md
│   └── editorial/guide.md
├── assets/                        # Wordmark, CSS and motion tokens
├── examples/
│   ├── web/atlas.html
│   ├── slides/storyboard.md
│   ├── motion/motion-lab.html
│   └── editorial/sequence.md
├── scripts/
│   ├── render_motion.py
│   └── check_examples.py
├── VALIDATION.md
├── CONTRIBUTING.md
├── CHANGELOG.md
└── LICENSE
```

## Project status

V2 extends the original web design language across four media and adds a dedicated motion-design system. The English and Simplified Chinese READMEs are maintained as peers; the current detailed skill references are primarily written in Simplified Chinese, with English names for patterns and concepts. Contributions to English reference translations are welcome.

See [VALIDATION.md](VALIDATION.md) for the actual verification scope and limitations. Native PPTX animation, print-production fidelity, full accessibility conformance, and import into every Agent client have not been certified. No private source document, conversation content, or personal screenshots are included.

## Contributing and license

Read [CONTRIBUTING.md](CONTRIBUTING.md) before submitting new patterns, examples, or medium-specific guidance. The repository is prepared with the [MIT license](LICENSE); third-party materials must retain their own applicable licenses.

**The goal is not to establish another universal template. It is to make every project capable of developing a language of its own.**
