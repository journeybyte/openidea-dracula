# OpenIDEA 版 Dracula 主题

从官方 [Dracula for VS Code](https://github.com/dracula/visual-studio-code) 主题（MIT）移植而来，包含 `Dracula Theme` 和 `Dracula Theme Soft` 两套配色。纯主题插件：无 WebAssembly、无权限声明、无需构建。

English: [README.md](README.md)

## 内置主题

| 主题 | 上游文件 | 配色特点 |
|---|---|---|
| Dracula Theme | `upstream/dracula.json` | `#282a36` 背景，Dracula 经典高饱和语法色 |
| Dracula Theme Soft | `upstream/dracula-soft.json` | `#282a36` 背景，前景色与 ANSI 色更柔和 |

两套主题均为 `dark` 类型，覆盖 OpenIDEA 全部可主题化 token：UI、编辑器、语法、ANSI 与终端 ANSI。

## 本地安装

1. 打开 OpenIDEA，按 `Ctrl+Alt+S` 进入 **Settings › Plugins**。
2. 点击齿轮 ⚙ → **Install Plugin from Disk…**，选择整个文件夹 `D:\workspace\openidea-dracula`。
   - 备选：**Install Plugin from Package File…** → 选 `plugin.toml` 或该目录打包后的 zip。
3. 在插件列表选中 **Dracula Theme**，点击 **Apply**。`Dracula Theme Soft` 同理。

切换与恢复：

- **Settings › Appearance › Theme** 中可选 `Dracula Theme` / `Dracula Theme Soft`。
- 点击 **Use Default Theme** 恢复内置主题。

安装后的文件位于：

```
%APPDATA%\ai.l0ng.openidea\plugins\journeybyte.dracula-theme\1.0.0\
```

无需执行 `openidea-plugin build`——插件包就是这个文件夹本身。

## 开发调试（免安装）

把插件文件夹放到任意项目的 `.openidea/plugins/journeybyte.dracula-theme/`，它会作为开发插件加载；修改后点 **Reload Plugins** 即可热更新，无需重装。

## 配色映射

遵循 OpenIDEA 官方文档 `docs/plugins/themes.md` 中的 VS Code → OpenIDEA 映射规则：

- VS Code `colors` → UI / 编辑器 token：`editor.background`、`sideBar.background`、`list.activeSelectionBackground`、`editor.selectionBackground`、`editor.findMatchBackground`、`editorBracketHighlight.foregroundN`、`terminal.ansi*` 等。
- VS Code `tokenColors` 的 TextMate scope → 语法 token：`keyword` → 粉色，`string` → 黄色，`comment` → 注释蓝，`entity.name.function` → 绿色，`entity.name.type` → 青色。
- VS Code 的 8 位带透明度色值（如 `#8be9fd50`）保留为 CSS 兼容的 8 位十六进制。
- 没有 VS Code 对应项的 token 从 Dracula 调色板推导：强调色紫 `#bd93f9`，链接青 `#8be9fd`，错误红 `#ff5555`，警告橙 `#ffb86c`，成功/新增绿 `#50fa7b`，忽略/注释 `#6272a4`。

## 重新生成主题文件

`upstream/*.json` 来自 Open VSX 上的 `dracula-theme.theme-dracula` 2.25.1，未做修改。替换为更新版本的上游文件后执行：

```sh
python tools/generate.py
```

生成脚本会断言 OpenIDEA token 集合不遗漏、不多出，防止升级时配色项丢失。

## 致谢与许可

原主题版权归 Dracula Theme contributors 所有，采用 MIT 许可（见 `LICENSE`）。OpenIDEA token 移植由本仓库完成。插件图标为按 Dracula 调色板绘制的简洁 SVG；上游原始 PNG 保留在 `upstream/icon.png`。
