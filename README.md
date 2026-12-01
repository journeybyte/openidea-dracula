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

## Regenerate theme files

`upstream/*.json` are the unmodified theme files from `dracula-theme.theme-dracula` 2.25.1 on Open VSX. After replacing them with a newer upstream version:

```sh
python tools/generate.py
```

The generator asserts that no OpenIDEA token is dropped or invented.

## Credits & licence

Original theme © Dracula Theme contributors, MIT (see `LICENSE`). Ported to OpenIDEA token names by this repository. Plugin icons are simple SVG adaptations of the Dracula palette; the original upstream PNG is kept in `upstream/icon.png`.
