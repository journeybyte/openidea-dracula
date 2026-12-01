# 项目概览

## 定位

OpenIDEA 的 Dracula 主题插件，提供 `Dracula Theme` 和 `Dracula Theme Soft` 两套深色主题。仓库本身即插件包：无 WebAssembly、无 capabilities、无构建步骤。

## 技术栈

| 项 | 现状 |
|---|---|
| 宿主 | OpenIDEA，`engines.openidea = "^1.2"` |
| 插件元数据 | `plugin.toml`，ID `journeybyte.dracula-theme`，版本 `1.0.0` |
| 上游主题 | Open VSX `dracula-theme.theme-dracula` 2.25.1（MIT）的 VS Code 主题 JSON |
| 生成脚本 | Python 3（`json`、`pathlib` 标准库），入口 `tools/generate.py` |
| 依赖与包管理 | 无第三方依赖，无 `package.json` / lockfile |
| 许可 | MIT（`LICENSE`） |

## 目录结构

```text
.
├── AGENTS.md                    # AI/开发者行为准则与场景导航
├── README.md / README.zh-CN.md  # 英文/中文使用说明
├── LICENSE                      # MIT 许可
├── plugin.toml                  # 插件清单与主题注册
├── icons/                       # 插件图标（浅色/深色）
│   ├── icon.svg
│   └── icon_dark.svg
├── themes/                      # 生成的 OpenIDEA 主题文件（由脚本维护）
│   ├── dracula.theme.json       # UI 主题，128 个 token
│   ├── dracula.scheme.json      # 编辑器配色方案，147 个 token
│   ├── dracula-soft.theme.json
│   └── dracula-soft.scheme.json
├── tools/
│   └── generate.py              # 上游 → 主题的生成器
├── upstream/                    # 未修改的上游 VS Code 主题
│   ├── dracula.json             # 195 个 colors，85 条 tokenColors
│   ├── dracula-soft.json        # 195 个 colors，85 条 tokenColors
│   └── icon.png                 # 上游原始图标
└── .openidea/                   # IDE 本地状态
    ├── .gitignore               # 忽略 shelf/ 与 changelists.json
    └── changelists.json         # IDE 本地 changelist，不纳入版本库
```

## 主题注册

`plugin.toml` 中每个 `[[contributes.themes]]` 对应一套主题：

| 名称 | UI 主题 `path` | 编辑器方案 `editor-scheme` |
|---|---|---|
| `Dracula Theme` | `themes/dracula.theme.json` | `themes/dracula.scheme.json` |
| `Dracula Theme Soft` | `themes/dracula-soft.theme.json` | `themes/dracula-soft.scheme.json` |

UI 主题 JSON 含 `id`、`name`、`kind: "dark"` 与 `tokens`；编辑器方案 JSON 含 `name` 与 `tokens`，不写 `id` / `kind`。

## 安装与开发

- 安装：**Settings › Plugins** → 齿轮 → **Install Plugin from Disk…** 选择仓库根目录；或 **Install Plugin from Package File…** 选择 `plugin.toml` / zip。
- 应用：在插件列表选择主题并点 **Apply**；**Use Default Theme** 恢复内置主题。
- 开发：把仓库放到 `<project>/.openidea/plugins/journeybyte.dracula-theme/`，修改后点 **Reload Plugins**，无需重新安装或构建。
- 生成：替换 `upstream/*.json` 后运行 `python tools/generate.py`，脚本会重写 `themes/` 下 4 个文件。

## 维护边界

- 事实源是 `upstream/` 与 `tools/generate.py`；`themes/` 是生成产物，不手改。
- 生成器与 token 契约见 `docs/ARCHITECTURE.md`。
- 本仓库不提供 REST API、运行时服务、数据库或测试套件；不生成 `docs/API_REFERENCE.md` 与 `docs/DATA_MODEL.md`。
