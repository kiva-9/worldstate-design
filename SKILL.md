---
name: worldstate-design
description: Create distinctive content-driven visual systems for websites, app storytelling surfaces, presentations, editorial documents, PDFs, motion graphics, explainer videos, and UI animation. Translate relationships, processes, evidence and narrative into meaningful spatial composition and temporal choreography rather than generic templates. Use when asked for WORLDSTATE, experimental editorial design, cross-media art direction, distinctive layouts, animated storytelling, or visual redesign. Deliver real, usable artifacts in the requested medium; preserve readability, accessibility, functional integrity and brand identity.
---

# WORLDSTATE / V2.0

**内容决定空间的形状，意义决定时间的变化。**

WORLDSTATE 是一套跨媒介设计方法，不是固定的科幻主题、配色包或模板集合。把信息之间真实存在的关系转译为边界、位置、距离、尺度、节点、路径和时间。用构图建立意义，用动效揭示变化，用停顿让观众理解。视觉的陌生感不能来自操作上的陌生感。

## 1. 选定工作路径

先阅读 [core/creative-method.md](core/creative-method.md)、[core/visual-language.md](core/visual-language.md)、[patterns/spatial-patterns.md](patterns/spatial-patterns.md)。根据交付物加载对应规范，跨媒介任务可以加载多项。不要为了使用技能而增加用户没要求的交付物。

| 目标 | 必读分支 | 参考实现 |
|---|---|---|
| Web、App 界面、交互专题 | [Web](mediums/web/guide.md)；有动画再读 Motion | [网页示例](examples/web/atlas.html)、[CSS](assets/worldstate.css) |
| PPT、Keynote、演讲与独立阅读幻灯片 | [Slides](mediums/slides/guide.md) | [分镜式幻灯片方案](examples/slides/storyboard.md) |
| UI 动效、网页动画、片头、动态图形、视频 | [Motion](mediums/motion/guide.md)、[Temporal patterns](patterns/temporal-patterns.md) | [Motion Lab](examples/motion/motion-lab.html)、[渲染脚本](scripts/render_motion.py) |
| PDF、报告、图文教程、书刊 | [Editorial](mediums/editorial/guide.md) | [编辑设计示例](examples/editorial/sequence.md) |

若涉及多种媒介，额外阅读 [core/cross-media.md](core/cross-media.md)。有运动的任何媒介都须阅读 Motion；静态媒介无需强行添加动画。参考文件中的网页专用数值只用于网页，不能直接当作 PPT、PDF 或视频的尺寸标准。

## 2. 内容优先的执行协议

1. **调查。** 读取真实材料、受众、目标、媒介、项目现有品牌与技术约束；先审计已有项目。区分事实、推测、隐喻。不得为图形好看而伪造数据或改变观点。识别必须保留的原文、功能、链接、品牌与格式。
2. **提取结构。** 列出主命题、支持证据、重要关系、阅读顺序、关键转折、下一步动作。关系不明的内容先用自然语言组织，不先挑构型。
3. **提出视觉命题。** 用一句话描述该作品独有的表达规则，例如“每一次工艺变化都穿过一个真实的材料边界”。内部探索 2–3 个明显不同的方向并择优；已有明确品牌时仅在约束内探索。不要为了凑方案反复换色，也不要让设计说明取代成品。
4. **建立语法。** 定义色场角色、字体层次、网格、节点、线型、重复锚点、密度变化；若有动效，同时定义时间轴、主动作、运动语义、静止段与交互中断规则。构图、色彩和运动必须能解释内容，不能从参考示例机械复制。
5. **编排场景。** 对每个关键页面、章节、幻灯片、镜头写下 `内容目的 → 关系 → 空间构型 → 时间变化（如适用）→ 用户/观众下一步`。整部作品至少保留一个稳定锚点；复杂与安静、密与疏的段落交替。结构相同的内容可以有意重复；结构不同的内容不必用相同布局。
6. **实现。** 按媒介规范交付真实可用的网页、可编辑演示文稿、PDF、动画或视频等。保持文本和关键元素可编辑/可访问，在条件允许时使用原生元素与可维护的源文件。动效使用可中断的状态变化或确定性时间轴。保留静态读法和正常操作路径。
7. **审查与迭代。** 读取 [core/review.md](core/review.md)。实际渲染作品、检查关键帧和极端尺寸、验证操作/阅读顺序，做至少一次有针对性的改版（对只请求设计审计或纯建议的任务，不擅自改动项目）。用户要求充分打磨时，在可用工具、时间、权限内继续迭代，直至重要问题收敛，而非第一次可运行即结束。不要虚称无限预算、完成了未运行的测试或人类历史首创。

## 3. 不可妥协的边界

- 表达服务真实内容；不使用随机线条、假坐标、假图表、虚构引文、乱码英文当设计。星图、轨道、荧光绿、倾斜边界都是可选，不是识别 WORLDSTATE 的必选元素。
- 视觉独特不等于交互异常。高频任务、复杂数据表、表单、结算与关键按钮保持可预测。禁止强制滚动劫持、强制动画等待、以动效掩盖错误或隐藏重要信息。
- 无障碍、阅读、信息真实性、实际功能和输出格式优先于视觉效果。网页支持减少动态效果；视频/演示必须检查文字停留时间、闪烁与字幕等。装饰绝不遮挡重要信息。
- 不强制改变客户品牌。迁移构图与运动的逻辑，而非强制套上默认六色。
- 不把每件作品都做成同一个世界地图。没有空间隐喻的内容可以采用更直接的结构；没有真实变化的内容可以完全静止。

## 4. 交付

交付用户要求的格式和实际源文件（在可行时），简明说明视觉命题、独特设计决策、运动机制、测试范围、未验证项和必要依赖。若缺少渲染器或目标应用，交付尽可能完整的源文件并诚实报告限制，不将 storyboard、截图或静态 mockup 冒充可运行产品。

最后问自己：去掉主题色和装饰，这个构图还在表达内容吗？关闭动画后它依然能被理解吗？若答案为否，重新设计；若动画打开时没有增加任何表达或反馈价值，删除它。
