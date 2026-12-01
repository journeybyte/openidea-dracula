#!/usr/bin/env python3
"""Regenerate OpenIDEA theme files from the bundled VS Code Dracula themes.

Source: dracula/visual-studio-code (MIT). Files in ../upstream are taken from
dracula-theme.theme-dracula 2.25.1 on Open VSX.
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UPSTREAM = ROOT / "upstream"
THEMES = ROOT / "themes"


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


# Comment typography, tuned for this port rather than copied from upstream.
#
# Upstream ships a single flat comment tone: 3.0:1 (dracula) and 3.6:1 (soft) on
# #282a36, with the soft variant collapsing to a 6% chroma grey. One flat tone is
# the real problem — a `// TODO` beside a five-line doc block is not the same kind
# of text, yet both read alike.
#
# So comments are graded in three steps on one hue (228°, the family the
# background sits in), and the soft variant keeps that hue instead of going grey:
#
#   comment  4.9-5.4:1   prose comments, line numbers, muted UI text
#   doc      6.0:1       `/** */`, docstrings, doc markup — actually read
#   faded    3.2:1       unused symbols, ignored files — keeps the "not in play"
#                        signal without vanishing
#
# Soft drops chroma (42% -> 26%) but keeps the hue, so it reads calm without
# turning into the muddy grey the upstream variant uses.
COMMENT_TEXT = {
    "#6272a4": {"comment": "#8f9dd4", "doc": "#9aa6d6", "faded": "#6775ad"},   # 5.39 / 5.97 / 3.20
    "#7b7f8b": {"comment": "#8f97b7", "doc": "#9fa7c6", "faded": "#6f779b"},   # 4.94 / 5.98 / 3.25
}

# Label.disabledForeground: the upstream #44475a is 1.56:1, low enough to read as
# a rendering bug rather than a disabled state.
FAINT = "#5f6269"  # 2.33:1

# editorIndentGuide: 10% white is 1.37:1 and disappears on dark panels.
INDENT_GUIDE = "#ffffff2e"        # 18% -> 1.78:1
INDENT_GUIDE_ACTIVE = "#ffffff5c"  # 36% -> 3.18:1


def text_color(color: str, role: str = "comment") -> str:
    """Restore a readable, cool-toned comment colour for the given role."""
    mapped = COMMENT_TEXT.get(color.lower())
    return mapped[role] if mapped else color


def with_alpha(color: str, alpha: str) -> str:
    if color.startswith("#") and len(color) == 7:
        return color + alpha
    if color.startswith("#") and len(color) == 9:
        return color[:7] + alpha
    return color


def make_palette(colors: dict) -> dict:
    def c(key: str, fallback: str) -> str:
        return colors.get(key, fallback).lower()

    raw_comment = c("activityBar.inactiveForeground", "#6272a4")

    return {
        "bg": c("editor.background", "#282a36"),
        "panel": c("sideBar.background", "#21222c"),
        "activity": c("activityBar.background", "#343746"),
        "dark": c("dropdown.border", "#191a21"),
        "selection": c("list.activeSelectionBackground", "#44475a"),
        "fg": c("foreground", "#f8f8f2"),
        "comment": text_color(raw_comment),
        "comment_doc": text_color(raw_comment, "doc"),
        "comment_faded": text_color(raw_comment, "faded"),
        "comment_dim": raw_comment,
        "faint": FAINT,
        "purple": c("editorGroup.border", "#bd93f9"),
        "pink": c("activityBarBadge.background", "#ff79c6"),
        "cyan": c("editorLink.activeForeground", "#8be9fd"),
        "green": c("gitDecoration.untrackedResourceForeground", "#50fa7b"),
        "red": c("errorForeground", "#ff5555"),
        "orange": c("inputValidation.warningBorder", "#ffb86c"),
        "yellow": c("terminal.ansiYellow", "#f1fa8c"),
    }


def ui_tokens(p: dict, colors: dict) -> dict:
    def c(key: str, fallback: str) -> str:
        return colors.get(key, fallback).lower()

    t = {
        # Surfaces
        "--bg-app": p["bg"],
        "--bg-elev": p["activity"],
        "--bg-popup": c("editorWidget.background", p["panel"]),
        "--bg-floating-toolbar": p["activity"],
        "--bg-hover": c("list.hoverBackground", p["selection"] + "75"),
        "--bg-selected": p["selection"],
        "--bg-selected-strong": c("selection.background", p["purple"]),
        "--bg-current-line": with_alpha(p["selection"], "55"),
        "--bg-debug-line": with_alpha(p["red"], "30"),
        "--bg-backdrop": p["dark"],
        "--bg-input": c("input.background", p["bg"]),
        # Lines
        "--border": p["selection"],
        "--border-popup": p["dark"],
        "--border-strong": p["comment_dim"],
        "--border-window": p["comment_dim"],
        "--control-off": p["comment_dim"],
        # Text
        "--fg-strong": p["fg"],
        "--fg-emphasis": p["fg"],
        "--fg": p["fg"],
        "--fg-secondary": p["comment"],
        "--fg-muted": p["comment"],
        "--fg-subtle": p["comment"],
        "--fg-faint": p["faint"],
        "--fg-gutter": text_color(c("editorLineNumber.foreground", p["comment"])),
        "--fg-icon": p["fg"],
        # Accent
        "--accent": p["purple"],
        "--link": p["cyan"],
        "--link-hover": c("terminal.ansiBrightCyan", "#a4ffff"),
        # Charts
        "--chart-series": p["pink"],
        # Status
        "--danger": p["red"],
        "--warning": p["orange"],
        "--success": p["green"],
        "--db-connected": p["green"],
        "--db-connected-ring": with_alpha(p["green"], "80"),
        "--info": p["cyan"],
        # VCS
        "--vcs-modified": c("gitDecoration.modifiedResourceForeground", p["cyan"]),
        "--vcs-added": c("gitDecoration.untrackedResourceForeground", p["green"]),
        "--vcs-deleted": c("gitDecoration.deletedResourceForeground", p["red"]),
        "--vcs-untracked": c("gitDecoration.untrackedResourceForeground", p["green"]),
        "--vcs-ignored": text_color(c("gitDecoration.ignoredResourceForeground", p["comment"]), "faded"),
        "--vcs-conflict": c("gitDecoration.conflictingResourceForeground", p["orange"]),
        "--gutter-modified": c("editorGutter.modifiedBackground", with_alpha(p["cyan"], "80")),
        "--gutter-added": c("editorGutter.addedBackground", with_alpha(p["green"], "80")),
        "--gutter-deleted": c("editorGutter.deletedBackground", with_alpha(p["red"], "80")),
        "--diff-modified": with_alpha(p["cyan"], "20"),
        "--diff-inserted": with_alpha(p["green"], "20"),
        "--diff-deleted": with_alpha(p["red"], "50"),
        "--diff-modified-stripe": with_alpha(p["cyan"], "40"),
        "--diff-inserted-stripe": with_alpha(p["green"], "40"),
        "--diff-deleted-stripe": with_alpha(p["red"], "60"),
        "--diff-conflict-stripe": with_alpha(p["orange"], "40"),
        "--diff-separator-wave": "var(--fg-subtle)",
        # Shadows and window controls
        "--shadow-popup": "0 6px 20px rgba(0, 0, 0, 0.45)",
        "--shadow-dialog": "0 0 0 0.5px rgba(0, 0, 0, 0.6), 0 10px 24px rgba(0, 0, 0, 0.35), 0 24px 72px rgba(0, 0, 0, 0.45)",
        "--traffic-close": "#ff5f57",
        "--traffic-close-border": "#e0443e",
        "--traffic-close-pressed": "#bf4942",
        "--traffic-glyph": "#4d0000",
        "--traffic-off": "#4b4c4f",
        "--traffic-off-border": "#404144",
        # Additive
        "--bg-stripe-tooltip": "var(--bg-tooltip)",
        "--fg-stripe-tooltip": "var(--fg-tooltip)",
        "--border-stripe-tooltip": "var(--border-tooltip)",
        "--shadow-stripe-tooltip": "var(--shadow-tooltip)",
        "--bg-tooltip": c("editorHoverWidget.background", p["bg"]),
        "--fg-tooltip": p["fg"],
        "--border-tooltip": c("editorHoverWidget.border", p["comment_dim"]),
        "--bg-control": p["activity"],
        "--bg-control-hover": p["selection"],
        "--bg-active": p["selection"],
        "--bg-scrim": "rgba(0, 0, 0, 0.45)",
        "--fg-on-accent": p["bg"],
        "--shadow-tooltip": "0 4px 12px rgba(0, 0, 0, 0.4)",
        "--shadow-balloon": "0 8px 24px rgba(0, 0, 0, 0.45)",
        "--bg-list-match": with_alpha(p["cyan"], "20"),
        "--fg-list-match": p["fg"],
        # Islands contract
        "--bg-frame": c("titleBar.activeBackground", p["panel"]),
        "--bg-island": p["bg"],
        "--bg-stripe-hover": "#ffffff17",
        "--bg-stripe-selected": "#ffffff29",
        "--fg-stripe-selected-active": p["fg"],
        "--fg-stripe-label": p["comment"],
        "--bg-tab-selected": c("tab.activeBackground", p["bg"]),
        "--border-tab-selected": c("tab.activeBorderTop", p["pink"]),
        "--bg-tab-selected-inactive": c("tab.inactiveBackground", p["panel"]),
        "--border-tab-selected-inactive": p["selection"],
        "--bg-tab-hover": "#ffffff17",
        "--border-editor-tabs": p["dark"],
        "--bg-tree-selected": p["selection"],
        "--bg-tree-selected-inactive": p["activity"],
        "--bg-tree-hover": "#ffffff10",
        "--bg-toolbar-hover": "#ffffff17",
        "--bg-toolbar-pressed": "#ffffff29",
        "--bg-toolbar-selected": p["selection"],
        "--bg-toolbar-selected-hover": p["purple"],
        "--bg-button-primary-hover": "var(--accent-hover)",
        "--fg-button-primary": p["bg"],
        "--bg-button": "transparent",
        "--border-button": p["comment_dim"],
        "--bg-field": c("input.background", p["bg"]),
        "--bg-checkbox": c("settings.checkboxBackground", p["panel"]),
        "--border-checkbox": p["comment_dim"],
        "--bg-toggle-on": p["green"],
        "--fg-toggle-on": p["bg"],
        "--bg-toggle-off": p["bg"],
        "--fg-toggle-off": p["comment_dim"],
        "--border-toggle": p["comment_dim"],
        "--bg-toggle-knob": p["comment_dim"],
        "--focus-ring-soft": c("focusBorder", p["comment_dim"]),
        "--scrollbar-thumb": "#ffffff33",
        "--scrollbar-thumb-hover": "#ffffff59",
        "--bg-search-match": with_alpha(p["orange"], "60"),
        "--bg-search-match-current": p["orange"],
        "--fg-search-match": p["bg"],
        "--bg-dialog": p["bg"],
        "--bg-popup-inline": c("editorWidget.background", p["panel"]),
        "--bg-popup-advertiser": c("editorWidget.background", p["panel"]),
        "--bg-feedback-info": with_alpha(p["cyan"], "20"),
        "--border-feedback-info": p["cyan"],
        "--bg-feedback-error": with_alpha(p["red"], "20"),
        "--border-feedback-error": p["red"],
        "--bg-feedback-warning": with_alpha(p["orange"], "20"),
        "--border-feedback-warning": p["orange"],
        "--bg-feedback-success": with_alpha(p["green"], "20"),
        "--border-feedback-success": p["green"],
        "--bg-counter": p["comment_dim"],
        "--fg-counter": p["bg"],
        "--bg-progress-track": p["selection"],
    }
    return t


def scheme_tokens(p: dict, colors: dict, token_colors: list) -> dict:
    def c(key: str, fallback: str) -> str:
        return colors.get(key, fallback).lower()

    def rules(scopes):
        wanted = set(scopes)
        found = []
        for rule in token_colors:
            scope = rule.get("scope", [])
            if isinstance(scope, str):
                scope = [scope]
            if wanted.intersection(scope):
                found.append(rule.get("settings", {}))
        return found

    def scope_color(scopes, fallback: str) -> str:
        for setting in reversed(rules(scopes)):
            if setting.get("foreground"):
                return setting["foreground"].lower()
        return fallback

    def scope_style(scopes, fallback: str) -> str:
        for setting in reversed(rules(scopes)):
            style = setting.get("fontStyle")
            if style:
                return "italic" if "italic" in style else fallback
        return fallback

    bracket = [c(f"editorBracketHighlight.foreground{i}", p["fg"]) for i in range(1, 6)]
    editor_warning = c("editorWarning.foreground", p["cyan"])

    t = {
        # Syntax
        "--syn-keyword": scope_color(["keyword", "storage.type", "storage.modifier"], p["pink"]),
        "--syn-string": scope_color(["string"], p["yellow"]),
        "--syn-type": scope_color(["entity.name.type"], p["cyan"]),
        "--syn-function": scope_color(["entity.name.function"], p["green"]),
        "--syn-function-call": scope_color(["meta.function-call"], p["green"]),
        "--syn-shell-command": p["yellow"],
        "--syn-comment": text_color(scope_color(["comment"], p["comment"])),
        "--syn-comment-style": "normal",
        "--syn-doc-comment": text_color(scope_color(["comment.block.documentation"], p["comment_dim"]), "doc"),
        "--syn-doc-comment-tag": scope_color(["comment.block.documentation keyword"], p["pink"]),
        "--syn-doc-comment-tag-effect": "none",
        "--syn-doc-comment-tag-value": p["orange"],
        "--syn-doc-markup": p["comment_doc"],
        "--syn-doc-markup-bg": "transparent",
        "--syn-docstring": text_color(scope_color(["string.quoted.docstring.multi"], p["comment"]), "doc"),
        "--syn-annotation": p["pink"],
        "--syn-decorator": scope_color(["meta.decorator"], p["green"]),
        "--syn-number": scope_color(["constant.numeric"], p["purple"]),
        "--syn-punct": scope_color(["punctuation"], p["fg"]),
        "--syn-variable": scope_color(["variable"], p["fg"]),
        "--syn-global": "var(--syn-variable)",
        "--syn-namespace": "var(--syn-variable)",
        "--syn-param": scope_color(["variable.parameter"], p["orange"]),
        "--syn-property": scope_color(["variable.other.property", "support.variable.property"], p["fg"]),
        "--syn-constant": scope_color(["constant"], p["purple"]),
        "--syn-python-local-variable": "var(--syn-variable)",
        "--syn-python-global-variable": "var(--syn-global)",
        "--syn-python-instance-attribute": "var(--syn-variable)",
        "--syn-python-class-attribute": "var(--syn-property)",
        "--syn-python-constant": "var(--syn-constant)",
        "--syn-python-property": "var(--syn-property)",
        "--syn-python-type-parameter": "var(--syn-type)",
        "--syn-python-parentheses": "var(--syn-punct)",
        "--syn-python-brackets": "var(--syn-punct)",
        "--syn-python-braces": "var(--syn-punct)",
        "--syn-python-nested-function": "var(--syn-function)",
        "--syn-python-method-call": "var(--syn-function-call)",
        "--syn-python-annotation": "var(--syn-annotation)",
        "--syn-python-format": p["cyan"],
        "--syn-python-builtin": "var(--syn-builtin)",
        "--syn-python-predefined-definition": "var(--syn-predefined)",
        "--syn-python-predefined-usage": "var(--syn-predefined)",
        "--syn-python-fstring": "var(--syn-string)",
        "--syn-python-bytes": "var(--syn-string)",
        "--syn-python-docstring-tag": "var(--syn-doc-comment-tag)",
        "--syn-python-docstring-tag-effect": "none",
        "--syn-python-docstring-keyword": "var(--syn-doc-comment-tag-value)",
        "--syn-php-variable": "var(--syn-property)",
        "--syn-php-function-call": "var(--syn-function)",
        "--syn-builtin": scope_color(["support.function"], p["cyan"]),
        "--syn-self": scope_color(["variable.language"], p["purple"]),
        "--syn-keyword-arg": p["orange"],
        "--syn-predefined": scope_color(["variable.other.predefined"], p["purple"]),
        "--syn-escape": scope_color(["constant.character.escape"], p["pink"]),
        "--syn-regexp": scope_color(["string.regexp"], p["yellow"]),
        "--syn-tag": scope_color(["entity.name.tag"], p["pink"]),
        "--syn-custom-tag": p["pink"],
        "--syn-attribute": scope_color(["entity.other.attribute-name"], p["green"]),
        "--syn-todo": p["cyan"],
        "--syn-link": scope_color(["markup.underline.link"], p["cyan"]),
        "--syn-markup-heading": scope_color(["markup.heading"], p["purple"]),
        "--syn-markup-code": scope_color(["markup.inline.raw"], p["green"]),
        "--syn-invalid": scope_color(["invalid"], p["red"]),
        "--syn-inline-value": p["comment"],
        "--syn-rainbow-1": bracket[0],
        "--syn-rainbow-2": bracket[1],
        "--syn-rainbow-3": bracket[2],
        "--syn-rainbow-4": bracket[3],
        "--syn-rainbow-5": bracket[4],
        "--syn-bracket-1": bracket[0],
        "--syn-bracket-2": bracket[1],
        "--syn-bracket-3": bracket[2],
        "--syn-bracket-4": bracket[3],
        "--syn-bracket-5": bracket[4],
        # Editor
        "--fg-editor": c("editor.foreground", p["fg"]),
        "--caret": c("editorCursor.foreground", p["fg"]),
        "--fg-line-number": text_color(c("editorLineNumber.foreground", p["comment"])),
        "--fg-line-number-current": c("editorLineNumber.activeForeground", p["fg"]),
        "--border-gutter": p["dark"],
        "--border-indent-guide": INDENT_GUIDE,
        "--border-indent-guide-active": INDENT_GUIDE_ACTIVE,
        "--border-right-margin": "#ffffff1a",
        "--bg-editor-selection": c("editor.selectionBackground", p["selection"]),
        "--bg-editor-selection-inactive": c("editor.selectionHighlightBackground", p["selection"]),
        "--fg-editor-selection": "inherit",
        "--bg-text-search-result": with_alpha(p["orange"], "40"),
        "--bg-text-search-result-current": p["orange"],
        "--bg-search-result": with_alpha(p["purple"], "20"),
        "--bg-matched-brace": c("editorBracketMatch.background", p["selection"]),
        "--matched-brace-weight": "700",
        "--bg-matched-tag": p["selection"],
        "--bg-fold-placeholder": p["activity"],
        "--fg-fold-placeholder": p["comment"],
        "--fg-fold-marker": p["comment"],
        "--fg-whitespace": "#ffffff1a",
        "--fg-unused": p["comment_faded"],
        "--fg-deprecated": p["comment_faded"],
        "--bg-identifier-under-caret": c("editor.wordHighlightBackground", with_alpha(p["cyan"], "50")),
        "--bg-identifier-under-caret-write": c("editor.wordHighlightStrongBackground", with_alpha(p["green"], "50")),
        "--fg-identifier-under-caret": "inherit",
        "--fg-identifier-under-caret-write": "inherit",
        "--fg-inlay": p["comment"],
        "--bg-inlay": p["activity"],
        "--wave-typo": p["green"],
        "--wave-error": p["red"],
        "--wave-warning": editor_warning,
        "--editor-error-decoration": f"underline wavy {p['red']}",
        "--editor-warning-decoration": f"underline wavy {editor_warning}",
        "--editor-warning-background": "transparent",
        "--bg-breakpoint-line": with_alpha(p["red"], "20"),
        "--fg-completion-match": p["purple"],
        "--bg-editor-inline": p["bg"],
        "--bg-editor-banner": with_alpha(p["purple"], "20"),
        "--fg-weak-warning": p["comment"],
        "--fg-bulb": p["yellow"],
    }

    for name in ["black", "red", "green", "yellow", "blue", "magenta", "cyan", "white",
                 "bright-black", "bright-red", "bright-green", "bright-yellow",
                 "bright-blue", "bright-magenta", "bright-cyan", "bright-white"]:
        key = "ansi" + name.title().replace("-", "")
        value = c("terminal." + key, p["fg"])
        t[f"--ansi-{name}"] = value
        t[f"--terminal-ansi-{name}"] = value
    return t


def write_theme(path: Path, theme_id: str, name: str, tokens: dict, header: str, scheme: bool = False) -> None:
    payload = {"name": name} if scheme else {"id": theme_id, "name": name, "kind": "dark"}
    payload["tokens"] = tokens
    path.write_text(header + json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def main() -> None:
    THEMES.mkdir(parents=True, exist_ok=True)
    # Token sets come from the reference theme shipped with OpenIDEA; keep them here
    # so regeneration does not silently drop a token.
    expected_ui = {
        "--bg-app", "--bg-elev", "--bg-popup", "--bg-floating-toolbar", "--bg-hover",
        "--bg-selected", "--bg-selected-strong", "--bg-current-line", "--bg-debug-line",
        "--bg-backdrop", "--bg-input", "--border", "--border-popup", "--border-strong",
        "--border-window", "--control-off", "--fg-strong", "--fg-emphasis", "--fg",
        "--fg-secondary", "--fg-muted", "--fg-subtle", "--fg-faint", "--fg-gutter",
        "--fg-icon", "--accent", "--link", "--link-hover", "--chart-series", "--danger",
        "--warning", "--success", "--db-connected", "--db-connected-ring", "--info",
        "--vcs-modified", "--vcs-added", "--vcs-deleted", "--vcs-untracked", "--vcs-ignored",
        "--vcs-conflict", "--gutter-modified", "--gutter-added", "--gutter-deleted",
        "--diff-modified", "--diff-inserted", "--diff-deleted", "--diff-modified-stripe",
        "--diff-inserted-stripe", "--diff-deleted-stripe", "--diff-conflict-stripe",
        "--diff-separator-wave", "--shadow-popup", "--shadow-dialog", "--traffic-close",
        "--traffic-close-border", "--traffic-close-pressed", "--traffic-glyph",
        "--traffic-off", "--traffic-off-border", "--bg-stripe-tooltip", "--fg-stripe-tooltip",
        "--border-stripe-tooltip", "--shadow-stripe-tooltip", "--bg-tooltip", "--fg-tooltip",
        "--border-tooltip", "--bg-control", "--bg-control-hover", "--bg-active", "--bg-scrim",
        "--fg-on-accent", "--shadow-tooltip", "--shadow-balloon", "--bg-frame", "--bg-island",
        "--bg-stripe-hover", "--bg-stripe-selected", "--fg-stripe-selected-active",
        "--fg-stripe-label", "--bg-tab-selected", "--border-tab-selected",
        "--bg-tab-selected-inactive", "--border-tab-selected-inactive", "--bg-tab-hover",
        "--border-editor-tabs", "--bg-tree-selected", "--bg-tree-selected-inactive",
        "--bg-tree-hover", "--bg-toolbar-hover", "--bg-toolbar-pressed",
        "--bg-toolbar-selected", "--bg-toolbar-selected-hover", "--bg-button-primary-hover",
        "--fg-button-primary", "--bg-button", "--border-button", "--bg-field", "--bg-checkbox",
        "--border-checkbox", "--bg-toggle-on", "--fg-toggle-on", "--bg-toggle-off",
        "--fg-toggle-off", "--border-toggle", "--bg-toggle-knob", "--focus-ring-soft",
        "--scrollbar-thumb", "--scrollbar-thumb-hover", "--bg-search-match",
        "--bg-search-match-current", "--fg-search-match", "--bg-list-match", "--fg-list-match",
        "--bg-dialog", "--bg-popup-inline", "--bg-popup-advertiser", "--bg-feedback-info",
        "--border-feedback-info", "--bg-feedback-error", "--border-feedback-error",
        "--bg-feedback-warning", "--border-feedback-warning", "--bg-feedback-success",
        "--border-feedback-success", "--bg-counter", "--fg-counter", "--bg-progress-track",
    }
    expected_scheme = {
        "--syn-keyword", "--syn-string", "--syn-type", "--syn-function", "--syn-function-call",
        "--syn-shell-command", "--syn-comment", "--syn-comment-style", "--syn-doc-comment",
        "--syn-doc-comment-tag", "--syn-doc-comment-tag-effect", "--syn-doc-comment-tag-value",
        "--syn-doc-markup", "--syn-doc-markup-bg", "--syn-docstring", "--syn-annotation",
        "--syn-decorator", "--syn-number", "--syn-punct", "--syn-variable", "--syn-global",
        "--syn-namespace", "--syn-param", "--syn-property", "--syn-constant",
        "--syn-python-local-variable", "--syn-python-global-variable",
        "--syn-python-instance-attribute", "--syn-python-class-attribute",
        "--syn-python-constant", "--syn-python-property", "--syn-python-type-parameter",
        "--syn-python-parentheses", "--syn-python-brackets", "--syn-python-braces",
        "--syn-python-nested-function", "--syn-python-method-call", "--syn-python-annotation",
        "--syn-python-format", "--syn-python-builtin", "--syn-python-predefined-definition",
        "--syn-python-predefined-usage", "--syn-python-fstring", "--syn-python-bytes",
        "--syn-python-docstring-tag", "--syn-python-docstring-tag-effect",
        "--syn-python-docstring-keyword", "--syn-php-variable", "--syn-php-function-call",
        "--syn-builtin", "--syn-self", "--syn-keyword-arg", "--syn-predefined", "--syn-escape",
        "--syn-regexp", "--syn-tag", "--syn-custom-tag", "--syn-attribute", "--syn-todo",
        "--syn-link", "--syn-markup-heading", "--syn-markup-code", "--syn-invalid",
        "--syn-inline-value", "--syn-rainbow-1", "--syn-rainbow-2", "--syn-rainbow-3",
        "--syn-rainbow-4", "--syn-rainbow-5", "--syn-bracket-1", "--syn-bracket-2",
        "--syn-bracket-3", "--syn-bracket-4", "--syn-bracket-5", "--fg-editor", "--caret",
        "--fg-line-number", "--fg-line-number-current", "--border-gutter",
        "--border-indent-guide", "--border-indent-guide-active", "--border-right-margin",
        "--bg-editor-selection", "--bg-editor-selection-inactive", "--fg-editor-selection",
        "--bg-text-search-result", "--bg-text-search-result-current", "--bg-search-result",
        "--bg-matched-brace", "--matched-brace-weight", "--bg-matched-tag",
        "--bg-fold-placeholder", "--fg-fold-placeholder", "--fg-fold-marker", "--fg-whitespace",
        "--fg-unused", "--fg-deprecated", "--bg-identifier-under-caret",
        "--bg-identifier-under-caret-write", "--fg-identifier-under-caret",
        "--fg-identifier-under-caret-write", "--fg-inlay", "--bg-inlay", "--wave-typo",
        "--wave-error", "--wave-warning", "--editor-error-decoration",
        "--editor-warning-decoration", "--editor-warning-background", "--bg-breakpoint-line",
        "--fg-completion-match", "--bg-editor-inline", "--bg-editor-banner", "--fg-weak-warning",
        "--fg-bulb", "--ansi-black", "--ansi-red", "--ansi-green", "--ansi-yellow",
        "--ansi-blue", "--ansi-magenta", "--ansi-cyan", "--ansi-white", "--ansi-bright-black",
        "--ansi-bright-red", "--ansi-bright-green", "--ansi-bright-yellow", "--ansi-bright-blue",
        "--ansi-bright-magenta", "--ansi-bright-cyan", "--ansi-bright-white",
        "--terminal-ansi-black", "--terminal-ansi-red", "--terminal-ansi-green",
        "--terminal-ansi-yellow", "--terminal-ansi-blue", "--terminal-ansi-magenta",
        "--terminal-ansi-cyan", "--terminal-ansi-white", "--terminal-ansi-bright-black",
        "--terminal-ansi-bright-red", "--terminal-ansi-bright-green",
        "--terminal-ansi-bright-yellow", "--terminal-ansi-bright-blue",
        "--terminal-ansi-bright-magenta", "--terminal-ansi-bright-cyan",
        "--terminal-ansi-bright-white",
    }

    variants = [
        ("dracula", "Dracula Theme", "upstream/dracula.json"),
        ("dracula-soft", "Dracula Theme Soft", "upstream/dracula-soft.json"),
    ]
    for theme_id, name, source in variants:
        upstream = load_json(UPSTREAM / Path(source).name)
        colors = upstream["colors"]
        p = make_palette(colors)
        ui = ui_tokens(p, colors)
        scheme = scheme_tokens(p, colors, upstream["tokenColors"])
        assert set(ui) == expected_ui, f"UI token mismatch: {set(ui) ^ expected_ui}"
        assert set(scheme) == expected_scheme, f"scheme token mismatch: {set(scheme) ^ expected_scheme}"
        write_theme(
            THEMES / f"{theme_id}.theme.json", theme_id, name, ui,
            f"// {name}: UI colours ported from Dracula for VS Code (MIT).\n",
        )
        write_theme(
            THEMES / f"{theme_id}.scheme.json", theme_id, name, scheme,
            f"// {name}: editor colour scheme ported from Dracula for VS Code (MIT).\n",
            scheme=True,
        )
        print(f"generated {theme_id}")


if __name__ == "__main__":
    main()
