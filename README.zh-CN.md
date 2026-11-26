<p align="center">
  <img src="assets/wordmark.svg" alt="WORLDSTATE — 形式追随意义" width="840">
</p>

# WORLDSTATE / 跨媒介设计体系

**内容决定空间的形状，变化决定时间的节奏。**

[English](README.md) · [Agent Skill](SKILL.md) · [版本记录](CHANGELOG.md) · [贡献指南](CONTRIBUTING.md)

WORLDSTATE 是一套跨媒介设计方法，也是一个面向 AI Agent 的全英文设计 Skill。它适用于网页、应用界面、演示文稿、编辑出版物、动态图形与视频。与其为熟悉的模板更换颜色和装饰，不如把内容中真实存在的关系转译成空间构图和时间编排。

WORLDSTATE 起源于一次实验性编辑设计，从网页设计 Skill 逐步扩展为跨媒介设计体系。配色、几何图形和示例都只是起点，而非必须遵循的审美标准。目标不是让每个作品都长得像 WORLDSTATE，而是让每个作品拥有自己的设计语言。

## 支持的媒介

| 媒介 | 设计方式 | 已包含 |
| --- | --- | --- |
| **Web / App** | 空间叙事、叙事与功能混排、响应式布局、无障碍交互 | 规范、CSS、离线 HTML 示例（[Atlas](examples/web/atlas.html)）、Playwright 通用审查脚本（[audit_web.py](scripts/audit_web.py)） |
| **Slides / PPT** | 分页构图、共享视觉锚点、分步演示、语义转场、`.pptx`/HTML 闭环 | 规范、四页分镜（[storyboard.md](examples/slides/storyboard.md)）、16:9 交互演示原型（[deck-preview.html](examples/slides/deck-preview.html)） |
| **Motion / 动效与视频** | UI 微交互、可中断状态机、动态文字、动态图形、确定性视频叙事 | 规范、时间 token（[motion-tokens.css](assets/motion-tokens.css)）、十种时间构型、Motion Lab（[motion-lab.html](examples/motion/motion-lab.html)）、MP4 渲染脚本（[render_motion.py](scripts/render_motion.py)） |
| **Editorial / 编辑设计** | 阅读节奏、排版、CSS Paged Media / Typst 分页、图表、视觉停顿 | 规范、文档编排大纲（[sequence.md](examples/editorial/sequence.md)）、A4 打印预览手册（[field-manual.html](examples/editorial/field-manual.html)） |

## 设计语言

默认配色来自早期作品：Ink 深墨绿 `#172322`、Paper 矿物纸 `#EDE9DE`、Signal 荧光黄绿 `#DCFA62`、Mist 雾紫 `#C2B7E2`、Ice 冰蓝 `#BFE1E4`、Ember 珊瑚橙 `#F5A183`。即使在新项目中全部更换这些颜色，也仍然可以使用 WORLDSTATE（参见采用全新配色的 [Deck Preview](examples/slides/deck-preview.html) 与 [Field Manual](examples/editorial/field-manual.html)）。其核心原则是：

- **内容决定形式。** 边界、节点、路径、尺度和留白表达真实关系，不是无意义的装饰。
- **变化决定运动。** 让真正发生变化的信息动起来，其他部分保持稳定。动画负责解释、连接、揭示或反馈。
- **连续不等于重复。** 不同观点拥有不同构图，但场景之间保留有意义的视觉锚点。
- **视觉陌生，操作熟悉。** 保留阅读体验、无障碍设计、可预期的交互和完整功能。
- **实现并审查。** 实际渲染作品，观察问题并迭代。提示词或效果图不是已经完成的产品。

### 九种空间构型

Atlas 世界索引 · Rift 空间裂隙 · Resonance 共鸣双域 · Faultline 地形断层 · Field Notes 观测记录 · Constellation 坐标罗盘 · Transect 叙事横断面 · Quiet Field 静默空间 · Horizon 开放末端。

参见[空间构型库](patterns/spatial-patterns.md)。它们是可组合、可变形的构图单元，而不是网页模板。

### 十种时间构型

Emergence 原点显现 · Trace 路径追踪 · Rift 裂隙揭示 · Resonance 关系共鸣 · Transform 同体变形 · Focus 视野切换 · Branch 路径分支 · Counterpoint 对位 · Stillness 静默 · Horizon 开放末端。

参见[时间构型库](patterns/temporal-patterns.md)。时间构型描述为什么要发生变化、如何表达变化，以及如何提供静态或减少动态的等价体验。UI 动效与线性视频不应共用固定时长。

## 快速开始

1. 将完整的 `worldstate-design/` 目录（或从 [Releases](https://github.com/kiva-9/worldstate-design/releases) 下载 `worldstate-design-<tag>.zip` 解压）放入 Agent 客户端支持的 Skills 目录，或通过其技能导入机制加载。如果不支持 Skills，可以让 Agent 直接读取 `SKILL.md` 与相关引用文件。
2. 调用 `worldstate-design` 并说明你希望交付的作品及目标语言（支持中文、英文等任意项目语言）。Skill 会按媒介选择分支，按需加载参考规范。
3. 让 Agent 实际实现、渲染并用审查脚本（如 `scripts/audit_web.py`）检查成品，而不只是提供设计方案。

本 Skill 不依赖指定模型、API Key、云服务或随包字体。实际交付依赖宿主 Agent 的工具能力；目前未对具体 Agent 客户端的导入兼容性进行认证。

**调用示例：**

> 使用 worldstate-design Skill 完成当前项目的设计与实现。根据真实内容创造独立的视觉命题与空间语法，而不是复制示例。涉及动画时，让有意义的状态变化、节奏与关系决定运动。保留可读性、无障碍、功能完整性和静态等价体验。在可用资源范围内实际渲染、审查、迭代，并交付真实可用的成品。

可以进一步指定 `WORLDSTATE / Web`、`WORLDSTATE / Slides`、`WORLDSTATE / Motion` 或 `WORLDSTATE / Editorial`。从 V1 的 `worldstate-web-design` 升级时，建议仅调用 V2，避免重复规则。

## 体验示例

直接在浏览器中打开以下英文离线 HTML，无需启动服务器或连接网络：

- [Atlas](examples/web/atlas.html)：采用默认六色方案的空间叙事网页示例。
- [Motion Lab](examples/motion/motion-lab.html)：12 秒、四幕动态图形，支持播放、暂停、拖动时间轴和关键帧导航。默认静止；减少动态模式提供稳定的关键帧。
- [Deck Preview](examples/slides/deck-preview.html)：采用非默认白昼炭黑/朱红配色与共享水平基线的 16:9 四页交互式幻灯片原型，支持键盘翻页、演讲备注切换与单页打印排版。
- [Field Manual](examples/editorial/field-manual.html)：采用非默认暖纸/蓝图配色、阶梯巡检断面与 A4 `@page` 分页规则的离线技术手册原型。

所有示例中的图形均为抽象关系示意，并非实测数据。[PPT 分镜](examples/slides/storyboard.md)与[编辑编排示例](examples/editorial/sequence.md)是设计结构说明，`deck-preview.html` 与 `field-manual.html` 是浏览器/打印原型，并非经过认证的原生 `.pptx` 或商业印前 PDF 成品。

### 导出 Motion Lab 视频

准备 Python、Playwright、Chromium/Chrome 以及支持 `libx264` 的 ffmpeg。在仓库根目录执行：

```sh
python3 -m pip install playwright
python3 -m playwright install chromium
python3 scripts/render_motion.py --output worldstate-motion.mp4
```

脚本会自动探测 Playwright 缓存或系统已安装的 Chrome/Chromium，也可通过 `--chromium /path/to/chromium` 手动指定路径。默认输出 12 秒、1280×720、24fps、无声的 H.264 MP4；使用 `--width 1920 --fps 30` 可调整规格（宽度需能被 32 整除）。

脚本按确定性时间轴逐帧渲染本例，不是通用视频引擎或 Remotion 插件。实际项目可以选择 CSS、SVG、Canvas、Remotion、Blender 或其他适合交付物的工具。

## 验证与通用交付审查

- **验证仓库示例**：安装 Playwright 与 Chrome/Chromium 后，执行 `python3 scripts/check_examples.py`（自动探测浏览器，或传入 `--chromium /path/to/chromium`），可检查全部四个离线 HTML 示例在四种宽度下的布局、锚点、幻灯片与动效控制、关键帧确定性及减少动态模式。
- **审查实际 Web / HTML 交付物**：运行通用审查脚本：
  ```sh
  python3 scripts/audit_web.py --target path/to/index.html --out-dir dist/audit --print-pdf
  ```
  可一键检测横向溢出、断链锚点、失效图片、脚本报错、`prefers-reduced-motion` 状态、自动保存多宽度截图并可选导出打印 PDF。测试范围详见 [VALIDATION.md](VALIDATION.md)。

## 文件结构

```text
worldstate-design/
├── SKILL.md                             # 全英文 Agent 统一入口
├── README.md                            # 英文文档
├── README.zh-CN.md                      # 简体中文文档
├── core/                                # 创作方法、视觉语法、跨媒介策略、二元质量门禁
├── patterns/                            # 空间构型库与时间构型库
├── mediums/
│   ├── web/guide.md
│   ├── slides/guide.md
│   ├── motion/guide.md
│   └── editorial/guide.md
├── assets/                              # 字标、CSS 基础层和动效 token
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
├── VALIDATION.md                        # 实际验证记录
├── CONTRIBUTING.md                      # 贡献指南
├── CHANGELOG.md                         # 版本记录
└── LICENSE
```

## 项目状态

V2.1 将 Skill 主体（`SKILL.md`、`core/`、`patterns/`、`mediums/`、`examples/`、`scripts/`）全面统一为英文，以提升各类 AI Agent 客户端的通用兼容性和上下文效率；仓库首页文档继续保持 `README.md` 与 `README.zh-CN.md` 中英文对等维护。在实际交付设计作品时，Skill 会保留并使用用户要求的任意目标语言（包括简体中文）。

实际测试范围与限制见 [VALIDATION.md](VALIDATION.md)。目前没有对原生 PPTX Morph 动画、商业印刷级排版精度、完整无障碍合规或所有 Agent 客户端进行认证。本项目不包含私人原始文档、私人对话内容或个人截图。

## 贡献与许可证

欢迎参阅[贡献指南](CONTRIBUTING.md)，提交新的构型、示例或媒介规范。仓库已按 [MIT 许可证](LICENSE)准备，第三方素材应保留各自适用的授权。

**WORLDSTATE 不想成为另一个通用模板，而是希望每个项目都能够发展出属于自己的语言。**
