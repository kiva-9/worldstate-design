# AGENTS.md — AI Collaboration Guide / AI 协作规范

本文档面向**维护和开发本仓库**的 AI Agent 与人类协作者；对外设计交付时由终端用户加载的执行入口仍是 [SKILL.md](SKILL.md)。

---

## 1. 定位与边界 / Scope (`AGENTS.md` vs `SKILL.md`)

- **`AGENTS.md`（本文件）**：约束如何修改、验证、同步文档与发布 `worldstate-design` 仓库本身。不会被打包进对外的 Skill ZIP。
- **[SKILL.md](SKILL.md)**：供 AI Agent 在外部用户项目中应用 WORLDSTATE 设计体系的运行时入口。保持其精简，具体规则放入 `core/`、`patterns/` 或 `mediums/<medium>/guide.md`。

---

## 2. 仓库结构 / Repository Map

| 路径 | 职责 | 是否进入 Skill 发行包 |
| --- | --- | --- |
| [SKILL.md](SKILL.md) | 全英文 Agent Skill 主入口与内容优先执行协议 | 是 |
| [README.md](README.md) / [README.zh-CN.md](README.zh-CN.md) | 中英文对等项目主页说明 | 是 |
| [CHANGELOG.md](CHANGELOG.md) | 版本变更记录（也是自动发版的版本号与 Notes 来源） | 是 |
| [CONTRIBUTING.md](CONTRIBUTING.md) | 贡献规范与仓库卫生要求 | 是 |
| [VALIDATION.md](VALIDATION.md) | 实际测试范围、复现命令与已知限制 | 是 |
| [LICENSE](LICENSE) | MIT 许可证 | 是 |
| `core/` · `patterns/` · `mediums/` | 纯英文创作方法、视觉语法、二元门禁、9 种空间构型、10 种时间构型与 4 大媒介指南 | 是 |
| `assets/` · `examples/` · `scripts/` | CSS/Motion Token、4 套离线 HTML 示例（`atlas.html` / `motion-lab.html` / `deck-preview.html` / `field-manual.html`）、2 份结构设计例以及 `audit_web.py` / `check_examples.py` / `render_motion.py` | 是 |
| [.github/workflows/release.yml](.github/workflows/release.yml) | GitHub Actions 零输入全自动发版工作流 | 否（`export-ignore`） |
| [.gitattributes](.gitattributes) / `AGENTS.md` | 归档过滤规则与仓库内部 AI 协作规范 | 否（`export-ignore`） |

---

## 3. 修改与协作规范 / Editing & Sync Rules

1. **语言分工（English-first Skill + 双语主页）**：
   - Skill 执行主体与内置示例（`SKILL.md`、`core/`、`patterns/`、`mediums/`、`examples/`、`assets/`、`scripts/`）统一保持**纯英文**（不含中文字符），以保障通用 Agent 兼容性并节省上下文 Token。
   - [README.md](README.md)、[README.zh-CN.md](README.zh-CN.md) 与 [CHANGELOG.md](CHANGELOG.md) 保持中英文同步维护，实质改动须同步更新。
2. **链接与 Frontmatter 完整性**：
   - 所有 Markdown 站内引用须使用有效的相对路径，提交前确认无断链。
   - 保持 [SKILL.md](SKILL.md) 顶部 YAML frontmatter 中的 `name: worldstate-design` 与非空 `description:`（含适用与负触发边界）不被破坏。
3. **离线示例与内容真实性**：
   - `examples/web/atlas.html`、`examples/motion/motion-lab.html`、`examples/slides/deck-preview.html` 与 `examples/editorial/field-manual.html` 必须保持单文件离线自包含，不依赖外链脚本、网络请求或未经授权的字体分发。
   - 示例图形表达抽象关系，禁止将装饰曲线或示意图包装为真实测量数据。
4. **仓库卫生与排除规则**：
   - 严禁提交个人本地路径、密钥/Token、`.DS_Store`、`dist/`、渲染产物（如 `.mp4` / 临时 `.pdf`）或未经授权的第三方素材。
   - 仅用于本仓库维护与 CI 的文件（如 `.github/`、`.gitattributes`、`AGENTS.md`）必须在 [.gitattributes](.gitattributes) 中标记 `export-ignore`，确保用户下载的 Skill ZIP 仅包含纯净可用文件。

---

## 4. 提交前验证门禁 / Verification Before Commit

- **文档或脚本改动**：校验全仓库 Markdown 相对链接无断链、Skill 主体文件不含中文字符，且 `scripts/*.py` 全部通过 `python3 -m py_compile`。
- **示例、样式或脚本改动**：运行 `python3 scripts/check_examples.py` 与 `python3 scripts/audit_web.py --target ...` 检查渲染与关键状态截图；若测试条件或覆盖范围发生变更，按实情更新 [VALIDATION.md](VALIDATION.md)，不虚报未执行或未通过的检查。

---

## 5. 自动化发版规范 / Automated Release Workflow

本仓库使用 [.github/workflows/release.yml](.github/workflows/release.yml) 实现**零输入全自动发版**，只需手动点击触发，无需在本地手工打包或渲染视频：

- **规划版本发版**：在 [CHANGELOG.md](CHANGELOG.md) 顶部新增 `## X.Y.Z — <副标题>` 节并推送至 `main`，随后在 GitHub **Actions → Release → Run workflow** 点击运行（或执行 `gh workflow run release.yml --ref main`）。工作流会自动采用 `X.Y.Z` 作为 `vX.Y.Z` Tag、拼接标题并提取该节正文作为 Release Notes。
- **快速补丁发版**：直接推送提交至 `main` 后触发 `Release` 工作流，若 `CHANGELOG.md` 顶部版本已发布且 `HEAD` 有新提交，工作流会自动将最新语义化 Tag 递增一个 patch 版本（如 `v2.1.0` → `v2.1.1`），并基于提交记录自动生成变更日志；若 `HEAD` 已被最新 Tag 标记则会安全报错退出，防止重复发版。
- **发行附件策略**：Release 仅挂载纯净的 `worldstate-design-<tag>.zip`。除非用户明确要求，AI 不应绕过 GitHub Actions 在本地手工发布 Release。
- **推送权限提示**：修改 `.github/workflows/` 下的工作流文件时，需通过 SSH 远程地址或拥有 `workflow` 权限范围的凭据推送。
