# 生成架构与配色映射

## 职责边界

| 位置 | 职责 | 是否手改 |
|---|---|---|
| `upstream/*.json` | 未修改的 VS Code Dracula 主题，提供 `colors` 与 `tokenColors` | 升级上游时整体替换 |
| `tools/generate.py` | 调色板提取、UI/编辑器 token 映射、契约断言、写出主题 JSON | 是，改映射或 token 时同步改断言 |
| `themes/*.json` | OpenIDEA 加载的 UI 主题与编辑器方案 | 否，由脚本生成 |
| `plugin.toml` | 声明插件元数据并把主题文件注册到 OpenIDEA | 是，新增主题时必须改 |

## 数据流

```text
upstream/dracula.json ─┐
                       ├─ tools/generate.py ── themes/dracula.theme.json
upstream/dracula-soft.json ┘                    themes/dracula.scheme.json
                                               themes/dracula-soft.theme.json
                                               themes/dracula-soft.scheme.json
                                                        │
                                                        ▼
                                              plugin.toml 注册 → OpenIDEA 加载
```

生成脚本以自身路径定位 `ROOT`，不依赖当前工作目录；输出采用 UTF-8、`indent=2`，并在文件头写入来源注释。

## 映射规则

- `make_palette(colors)` 从 VS Code color key 提取 15 个基础色（背景、面板、前景、注释文字、注释原色、紫、粉、青、绿、红、橙、黄）；缺失时用 Dracula 默认值。
- `text_color(color, role)` 把上游偏暗的注释色映射到可读档位，`COMMENT_TEXT` 按语义分三档（`comment` 普通 4.9 / `doc` 文档 6.0 / `faded` 失效 3.2）：`#6272a4` → `#8f9dd4` / `#9aa6d6` / `#6775ad`，`#7b7f8b` → `#8f97b7` / `#9fa7c6` / `#6f779b`（Soft 同色相、同明度，只降彩度）。
- `--syn-comment-style` 固定写 `normal`，不跟随上游 `fontStyle`；OpenIDEA 没有 `--syn-doc-comment-style`，无法只给文档注释加斜体。
- `FAINT`（`#5f6269`）、`INDENT_GUIDE`（`#ffffff2e`）、`INDENT_GUIDE_ACTIVE`（`#ffffff5c`）修正上游过淡的禁用文字与缩进参考线。
- 边框与控件填充读 `p["comment_dim"]`（上游原色），避免提亮后线条发硬。
- `ui_tokens(p, colors)` 生成 128 个 `--*` UI token，覆盖背景、边框、文本、状态、VCS、diff、浮层、控件、滚动条与 Islands 契约。
- `scheme_tokens(p, colors, token_colors)` 生成 147 个编辑器 token，覆盖语法、Python/PHP 细分、括号彩虹色、编辑器行为与 ANSI 终端色。
- `c(key, fallback)` 统一处理上游 color 缺失：取 `colors[key]` 并转小写，否则回退到调色板色或预设值。
- `with_alpha(color, alpha)` 对 7 位或 9 位 `#` 色值替换末尾 alpha；其他格式原样返回。8 位十六进制保持 CSS `color-mix` 兼容写法。
- TextMate scope 可为字符串或列表；`rules()` 取交集命中，`scope_color()` 与 `scope_style()` 从后往前遍历，最后一条带 `foreground` / `fontStyle` 的规则生效。
- ANSI 色同时写为 `--ansi-*` 与 `--terminal-ansi-*`，值来自 `terminal.ansi*` 或 `terminal.ansiBright*`，缺失回退到前景色。
- 无 VS Code 对应项的 token 使用 Dracula 调色板或 `var(--...)` 引用派生，不写入上游不存在的颜色。

## 输出契约

- `write_theme()` 对 UI 主题写 `{"id", "name", "kind": "dark", "tokens"}`；对编辑器方案写 `{"name", "tokens"}`，不写 `id` / `kind`。
- `expected_ui` 与 `expected_scheme` 是 token 名集合的硬约束；每套主题必须恰好生成 128 个 UI token 与 147 个方案 token。
- 两套主题共用同一生成逻辑与 token 集合，差异仅来自上游 `colors` / `tokenColors` 的色值。

## 校验与失败方式

- `assert set(ui) == expected_ui`：UI token 遗漏或多出时抛 `AssertionError`，打印差异集合。
- `assert set(scheme) == expected_scheme`：编辑器方案 token 遗漏或多出时同样失败。
- 断言在写文件前执行；失败时不会产出半套主题。
- 成功时每个变体打印一行 `generated <theme_id>`，共两行。

## 注意事项

- 改 token 名必须同步修改三处：生成函数中的字典、`expected_ui` / `expected_scheme`、必要时 `plugin.toml` 的主题注册。
- 新增主题变体需在 `variants` 列表追加条目，并在 `plugin.toml` 增加对应的 `[[contributes.themes]]`。
- 升级上游时保留 `upstream/*.json` 原样，同时更新 `README.md`、`README.zh-CN.md` 与脚本文档字符串中的版本号。
- 不要用主题 JSON 的 diff 反推配色规则；以生成脚本中的映射函数和上游文件为准。
