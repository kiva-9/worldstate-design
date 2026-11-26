# Changelog / 版本记录

## 2.1.0 — English-first Skill, cross-media HTML prototypes & web auditor / 全英文 Skill、可运行跨媒介示例与通用审查工具

- Translated the entire Skill package (`SKILL.md`, `core/`, `patterns/`, `mediums/`, `examples/`, `scripts/`) into English while maintaining bilingual peer `README.md` and `README.zh-CN.md`.
- Added explicit negative triggers in `SKILL.md`, linked previously unreferenced `assets/motion-tokens.css` from `SKILL.md` and `mediums/motion/guide.md`, and upgraded `core/review.md` into a binary pass/fail gate.
- Added Hybrid App & Data Surfaces guidance to `mediums/web/guide.md`, `.pptx` + LibreOffice/PNG review guidance to `mediums/slides/guide.md`, and CSS Paged Media / Typst / `pdftoppm` pipelines to `mediums/editorial/guide.md`.
- Added two non-default-palette offline HTML prototypes (`examples/slides/deck-preview.html` and `examples/editorial/field-manual.html`) to break visual anchoring on the default dark/orbital motif.
- Added general-purpose `scripts/audit_web.py` (multi-width overflow, anchor, image, reduced-motion, screenshot, and `--print-pdf` checks) plus automatic Chrome/Chromium discovery across `audit_web.py`, `check_examples.py`, and `render_motion.py`.

将 Skill 规范与示例全面统一为英文（保持中英文对等 README），补充负触发边界、接入 `motion-tokens.css`、升级二元质量门禁与混合应用/PPT/PDF 工程闭环，新增两套非默认配色的离线可运行示例，并增加通用审查脚本 `audit_web.py` 与 Chrome/Chromium 自动探测。

## 2.0.0 — cross-media design / 跨媒介设计

- Unified Web, Slides, Motion, and Editorial under a single Agent Skill.
- Added ten temporal patterns, motion direction, timing, easing, interruption, accessibility, video and audio guidance.
- Included an offline interactive Motion Lab and deterministic MP4 rendering script.
- Preserved the nine original spatial patterns and optional Web design tokens.
- Added bilingual READMEs, contribution guidelines, verification notes and repository licensing files.

统一四种媒介入口，新增十种时间构型与完整动效指导，提供交互式动效实验室和视频导出脚本，保留原空间语法，补充双语开源文档。

## 1.0.0 — Web design / 网页设计

Original spatial narrative web-design skill, six-color palette, nine spatial patterns, optional CSS and an offline example.

初始空间叙事网页 Skill，六色配色、九种空间构型、可选 CSS 与离线示例。
