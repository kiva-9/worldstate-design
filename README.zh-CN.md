<p align="center">
  <img src="assets/wordmark.svg" alt="WORLDSTATE — 形式追随意义" width="840">
</p>

# WORLDSTATE / 跨媒介设计体系

**内容决定空间的形状，变化决定时间的节奏。**

[English](README.md) · [Agent Skill](SKILL.md) · [版本记录](CHANGELOG.md) · [贡献指南](CONTRIBUTING.md)

WORLDSTATE 是一套跨媒介设计方法，也是一个为 AI Agent 准备的设计 Skill。它适用于网页、应用界面、演示文稿、编辑出版物、动态图形与视频。与其为熟悉的模板更换颜色和装饰，不如把内容中真实存在的关系转译成空间构图和时间编排。

WORLDSTATE 起源于一次实验性编辑设计，从网页设计 Skill 逐步扩展为跨媒介设计体系。配色、几何图形和示例都只是起点，而非必须遵循的审美标准。目标不是让每个作品都长得像 WORLDSTATE，而是让每个作品拥有自己的设计语言。

## 支持的媒介

| 媒介 | 设计方式 | 已包含 |
| --- | --- | --- |
| **Web / App** | 空间叙事、导航、响应式布局、无障碍交互 | 规范、CSS、离线 HTML 示例 |
| **Slides / PPT** | 分页构图、共享视觉锚点、分步演示、语义转场 | 规范、四页分镜方案 |
| **Motion / 动效与视频** | UI 微交互、状态变化、动态文字、动态图形、视频叙事 | 规范、时间 token、十种时间构型、交互式 Motion Lab、MP4 渲染脚本 |
| **Editorial / 编辑设计** | 阅读节奏、排版、分页、信息图、章节与视觉停顿 | 规范、文档编排示例 |

## 设计语言

默认配色来自早期作品：Ink 深墨绿 `#172322`、Paper 矿物纸 `#EDE9DE`、Signal 荧光黄绿 `#DCFA62`、Mist 雾紫 `#C2B7E2`、Ice 冰蓝 `#BFE1E4`、Ember 珊瑚橙 `#F5A183`。即使在新项目中全部更换这些颜色，也仍然可以使用 WORLDSTATE。其核心原则是：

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

1. 将完整的 `worldstate-design/` 目录放入 Agent 客户端支持的 Skills 目录，或通过其技能导入机制加载。如果不支持 Skills，可以让 Agent 直接读取 `SKILL.md` 与相关引用文件。
2. 调用 `worldstate-design` 并说明你希望交付的作品。Skill 会按媒介选择分支，按需加载参考规范。
3. 让 Agent 实际实现、渲染和检查成品，而不只是提供设计方案。

本 Skill 不依赖指定模型、API Key、云服务或随包字体。实际交付依赖宿主 Agent 的工具能力；目前未对具体 Agent 客户端的导入兼容性进行认证。

**调用示例：**

> 使用 worldstate-design Skill 完成当前项目的设计与实现。根据真实内容创造独立的视觉命题与空间语法，而不是复制示例。涉及动画时，让有意义的状态变化、节奏与关系决定运动。保留可读性、无障碍、功能完整性和静态等价体验。在可用资源范围内实际渲染、审查、迭代，并交付真实可用的成品。

可以进一步指定 `WORLDSTATE / Web`、`WORLDSTATE / Slides`、`WORLDSTATE / Motion` 或 `WORLDSTATE / Editorial`。从 V1 的 `worldstate-web-design` 升级时，建议仅调用 V2，避免重复规则。

## 体验示例

直接在浏览器中打开以下 HTML，无需启动服务器或连接网络：

- [Atlas](examples/web/atlas.html)：空间叙事网页设计示例。
- [Motion Lab](examples/motion/motion-lab.html)：12 秒、四幕动态图形，支持播放、暂停、拖动时间轴和关键帧导航。默认静止；减少动态模式提供稳定的关键帧。

HTML 示例目前使用中文文案，图形为抽象关系示意，并非测量数据。[PPT 分镜](examples/slides/storyboard.md)与[编辑编排示例](examples/editorial/sequence.md)是设计示例，并不是已制作完成的 PPTX 或 PDF 文件。

### 导出 Motion Lab 视频

准备 Python、Playwright、Chromium 以及支持 `libx264` 的 ffmpeg。在仓库根目录执行：

```sh
python -m pip install playwright
python -m playwright install chromium
python scripts/render_motion.py --output worldstate-motion.mp4
```

也可以使用已有的系统 Chromium，添加 `--chromium /path/to/chromium`。默认输出 12 秒、1280×720、24fps、无声的 H.264 MP4。使用 `--width 1920 --fps 30` 可以调整规格，宽度需要能被 32 整除。中文示例建议在系统中安装支持中文的字体；本项目不分发字体文件。

脚本按确定性时间轴逐帧渲染本例，不是通用视频引擎或 Remotion 插件。实际项目可以选择 CSS、SVG、Canvas、Remotion、Blender 或其他适合交付物的工具。

## 验证示例

安装 Playwright 与 Chromium 后，执行 `python scripts/check_examples.py`（或添加 `--chromium /path/to/chromium`），可检查四种屏幕宽度、导航、动效控制、关键帧确定性及减少动态模式。具体范围见 [VALIDATION.md](VALIDATION.md)。

## 文件结构

```text
worldstate-design/
├── SKILL.md                       # Agent 统一入口
├── README.md                      # 英文文档
├── README.zh-CN.md                # 简体中文文档
├── core/                          # 创作方法、视觉语法、跨媒介策略、审查
├── patterns/                      # 空间构型库与时间构型库
├── mediums/
│   ├── web/guide.md
│   ├── slides/guide.md
│   ├── motion/guide.md
│   └── editorial/guide.md
├── assets/                        # 字标、CSS 和动效 token
├── examples/
│   ├── web/atlas.html
│   ├── slides/storyboard.md
│   ├── motion/motion-lab.html
│   └── editorial/sequence.md
├── scripts/
│   ├── render_motion.py
│   └── check_examples.py
├── VALIDATION.md                  # 实际验证记录
├── CONTRIBUTING.md                # 贡献指南
├── CHANGELOG.md                   # 版本记录
└── LICENSE
```

## 项目状态

V2 将原网页设计语言拓展至四种媒介，并加入独立的动画设计体系。中英文 README 对等维护；目前详细 Skill 参考规范主要为简体中文，构型和概念附英文名称，欢迎贡献英文规范翻译。

实际测试范围与限制见 [VALIDATION.md](VALIDATION.md)。目前没有对原生 PPTX 动画、印刷级排版精度、完整无障碍合规或所有 Agent 客户端进行认证。本项目不包含私人原始文档、私人对话内容或个人截图。

## 贡献与许可证

欢迎参阅[贡献指南](CONTRIBUTING.md)，提交新的构型、示例或媒介规范。仓库已按 [MIT 许可证](LICENSE)准备，第三方素材应保留各自适用的授权。

**WORLDSTATE 不想成为另一个通用模板，而是希望每个项目都能够发展出属于自己的语言。**
