# Dracula Theme for OpenIDEA

Dracula / Dracula Theme Soft ported from the official [Dracula for VS Code](https://github.com/dracula/visual-studio-code) theme (MIT). Theme plugin only: no WebAssembly, no permissions, no build step.

中文文档：[README.zh-CN.md](README.zh-CN.md)

## Themes

| Theme | Source | Base palette |
|---|---|---|
| Dracula Theme | `upstream/dracula.json` | `#282a36` background, vivid Dracula syntax colours |
| Dracula Theme Soft | `upstream/dracula-soft.json` | `#282a36` background, softened foreground / ANSI colours |

Both are `dark` themes and set every themeable OpenIDEA token (UI, editor, syntax, ANSI and terminal ANSI).

## Install

1. **Settings › Plugins** → gear menu → **Install Plugin from Disk…**, select this folder.
   Alternative: **Install Plugin from Package File…** → select `plugin.toml` or a zip of this folder.
2. In **Settings › Plugins**, select **Dracula Theme** and press **Apply**. Use **Use Default Theme** to revert.
3. For development, symlink/copy this folder to `<project>/.openidea/plugins/journeybyte.dracula-theme/`; edits are picked up via **Reload Plugins**.

No `openidea-plugin build` is needed — the package is the folder.

## Colour mapping

Follows the mapping in OpenIDEA's `docs/plugins/themes.md`:

- VS Code `colors` → UI/editor tokens (`editor.background`, `sideBar.background`, `list.activeSelectionBackground`, `editor.selectionBackground`, `editor.findMatchBackground`, `editorBracketHighlight.foregroundN`, `terminal.ansi*`, …).
- VS Code `tokenColors` TextMate scopes → syntax tokens (`keyword` → pink, `string` → yellow, `comment` → comment blue, `entity.name.function` → green, `entity.name.type` → cyan, …).
- Alpha-hex values from VS Code (e.g. `#8be9fd50`) are preserved as CSS `color-mix`-compatible 8-digit hex.
- Tokens without a VS Code counterpart are derived from the Dracula palette: accent = purple `#bd93f9`, link = cyan `#8be9fd`, danger/error = red `#ff5555`, warning = orange `#ffb86c`, success/added = green `#50fa7b`, ignored/comment = `#6272a4`.

### Comment readability

Comments are the longest continuous text in a code base, yet upstream gives them one flat tone (`#6272a4` = 3.03:1, Soft `#7b7f8b` = 3.56:1 with chroma squeezed to 6%), so a `// TODO` and a five-line doc block look identical. This port grades them in three steps on a single hue (228°, the family the background sits in):

| tier | tokens | Dracula | Soft | contrast |
|---|---|---|---|---|
| prose comments | `--syn-comment`, `--fg-line-number`, `--fg-gutter`, `--fg-secondary/-muted/-subtle`, `--fg-fold-placeholder/-marker` | `#8f9dd4` | `#8f97b7` | 5.39 / **4.94** |
| documentation | `--syn-doc-comment`, `--syn-doc-markup`, `--syn-docstring` | `#9aa6d6` | `#9fa7c6` | 5.97 / **5.98** |
| dead weight | `--fg-unused`, `--fg-deprecated`, `--vcs-ignored` | `#6775ad` | `#6f779b` | 3.20 / **3.25** |
| doc tags (accent) | `--syn-doc-comment-tag` | upstream pink | upstream pink | left loud on purpose |
| disabled text | `--fg-faint` | `#5f6269` | `#5f6269` | 1.56 → **2.33** |
| indent guides | `--border-indent-guide` / `-active` | `#ffffff2e` / `#ffffff5c` | same | 1.37 → **1.78 / 3.18** |

**What Soft means here**: same hue and lightness as the full variant, chroma only drops from **42% to 26%** — the calm comes from lower saturation, not from turning comments to neutral grey the way upstream does.

**Comments stay upright.** `--syn-comment-style` is pinned to `normal`; no italics. Italics are the One Dark / Nord convention, but OpenIDEA's switch is global (there is no `--syn-doc-comment-style`), so it would hit every comment instead of only doc blocks.

Borders (`--border-strong`, `--border-window`, `--border-tooltip`, `--border-button`, `--border-checkbox`, `--border-toggle`), control fills (`--bg-counter`, `--bg-toggle-knob`, `--control-off`) and terminal `ansiBrightBlack` keep the upstream tone via `comment_dim`, so the chrome does not turn harsh. The mapping lives in `COMMENT_TEXT` in `tools/generate.py` as `{"#7b7f8b": {"comment": "#8f97b7", "doc": "#9fa7c6", "faded": "#6f779b"}}`.

## Regenerate theme files

`upstream/*.json` are the unmodified theme files from `dracula-theme.theme-dracula` 2.25.1 on Open VSX. After replacing them with a newer upstream version:

```sh
python tools/generate.py
```

The generator asserts that no OpenIDEA token is dropped or invented.

## Credits & licence

Original theme © Dracula Theme contributors, MIT (see `LICENSE`). Ported to OpenIDEA token names by this repository. Plugin icons are simple SVG adaptations of the Dracula palette; the original upstream PNG is kept in `upstream/icon.png`.
