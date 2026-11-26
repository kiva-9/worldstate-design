# Validation / 验证记录 — V2.0.0

## What was tested / 已测试

- **Web + Motion HTML:** Chromium via Playwright at 1440, 768, 390 and 320 CSS pixels. Document width matched viewport width; Web fragment links resolved; Motion chapter selection and current time matched. No page errors were observed during these checks. / 两个 HTML 示例在四种宽度下没有页面级横向溢出，网页锚点与动效章节导航正常，测试过程未发现页面脚本异常。
- **Motion controls:** play, pause, seeking by chapter during playback, reduced-motion preference changes, disabled continuous playback under reduced motion, and matching selected frame and time slider. / 播放、暂停、播放途中切换章节、动态减少模式及时间轴状态一致性检查通过。
- **Determinism:** PNG screenshots at 7.5 seconds were byte-identical after seeking away and back within one browser session. / 同一浏览器会话内，跳转前后的 7.5 秒关键帧截图字节一致。
- **Visual review:** sampled scene starts, motion peaks and holds across the four scenes; desktop and mobile screenshots inspected. Improved the timeline contrast over pale color fields and fixed reduced-motion slider alignment. / 检查四幕的起始、动作峰值、停稳关键帧及桌面和移动端截图，改进浅色区域时间轴的辨识度，修复减少动态模式的时间轴对齐。

- **MP4 export:** actual default render succeeded; ffprobe confirmed H.264, 1280×720, 24 fps, 288 frames, 12 seconds; ffmpeg decoded the entire stream without errors. Sampled frames were inspected, not a real-time audiovisual playback review. / 默认 MP4 实际导出成功，确认 H.264、1280×720、24fps、288 帧、12 秒；完整视频流解码无报错。已抽查关键帧，未进行完整实时音画播放审查。

Reproduce / 复现：`python scripts/check_examples.py --chromium /path/to/chromium`

## Known limits / 限制

- The examples use self-contained HTML loaded with Playwright `set_content` because the test environment blocks `file://` navigation. Normal local browser opening is intended but was not separately verified in that environment. / 测试环境限制 `file://`，改用 HTML 内容加载；未单独验证该环境下的本地文件导航。
- Chromium only; not a certification of Safari, Firefox, touch hardware, assistive technology, WCAG conformance, or import into a particular Agent client. / 仅测试 Chromium，不代表其他浏览器、触控设备、辅助技术、完整无障碍标准或 Agent 客户端导入认证。
- Motion Lab preserves a 16:9 stage on mobile; video text scales with the stage. Controls and explanatory text reflow. / 移动端保留 16:9 视频画面，画面文字随之缩小；控制区和说明文字响应式重排。
- Slides and Editorial supply guidance and storyboards, not validated PPTX or PDF examples. No native Morph transition, print-production or professional accessibility audit was performed. / 演示与编辑设计分支提供指南与分镜，不包含已经验证的 PPTX 或 PDF 示例；未进行原生 Morph、印刷生产或专业无障碍认证。
