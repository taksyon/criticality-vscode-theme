#!/usr/bin/env python3
"""Generate Criticality Fusion + Fusion High Contrast from one palette."""
import copy
import json
import sys

REPO = sys.argv[1]
base = json.load(open(f"{REPO}/themes/criticality-color-theme.json"))

# ---------------------------------------------------------------- palettes
DARK = dict(
    # surfaces: graphite moderator / vacuum vessel
    bg="#0f1015", bg2="#0b0c10", bg3="#08090c", term="#050608",
    widget="#14161c", line="#181a21", hover="#1a1c24", inactiveSel="#1f222b",
    border="#262a34", borderDim="#1a1c23",
    fg="#d0d5e0", fgBright="#f4f6fb", prop="#e3e7f0", desc="#8f97ab",
    muted="#4c5367", disabled="#4c5367", comment="#767e95", op="#8a92a8", tabInactive="#737b90",
    # nuclear-science accents
    accent="#ff5fc8",      # tokamak plasma (deuterium Balmer glow)
    accentDim="#c94a9e",   # cooled plasma
    accentBtn="#b83d8f",
    func="#5cb6ff",        # bremsstrahlung blue
    type="#6ff2a4",        # tritium green (gaseous tritium light sources)
    string="#c4b5ff",      # xenon lavender (Xe discharge)
    number="#ffd166",      # sodium D-line gold (589 nm)
    numberDim="#d4a94a",
    corium="#ff8a50",      # corium orange (molten core)
    escape="#7ff0ff",      # Cherenkov flash
    ns="#8fb39a",          # trinitite glass
    error="#ff5468",       # SCRAM red
    warning="#ffd166", info="#5cb6ff", hint="#7ff0ff",
    added="#6ff2a4", link="#5cb6ff",
    focus="#ff5fc8", activeBorder="#ff5fc8",
    ansiBlack="#0f1015",
)

HC = dict(
    # grey vessel, pure black cursor line
    bg="#1f2025", bg2="#18191d", bg3="#131417", term="#0a0a0c",
    widget="#131417",
    line="#000000", hover="#00000066", inactiveSel="#ffffff1f",
    border="#9aa1b2", borderDim="#6c7385",
    fg="#f0f2f7", fgBright="#ffffff", prop="#ffffff", desc="#c3c9d6",
    muted="#a3aaba", disabled="#787f91", comment="#b0b8c8", op="#c3c9d6", tabInactive="#c3c9d6",
    accent="#ff8ad8", accentDim="#f070c4", accentBtn="#a3297a",
    func="#8fd0ff", type="#8dffbe", string="#d9ceff", number="#ffe08a",
    numberDim="#f0c96a", corium="#ffa877", escape="#a6f6ff", ns="#b5d6bf",
    error="#ff8494", warning="#ffe08a", info="#8fd0ff", hint="#a6f6ff",
    added="#8dffbe", link="#8fd0ff",
    focus="#a6f6ff", activeBorder="#ff8ad8",
    ansiBlack="#000000",
)


def a(hex_, alpha):
    return hex_[:7] + alpha


def colors(p, hc):
    A = p["accent"]
    c = {
        "foreground": p["fg"],
        "descriptionForeground": p["desc"],
        "disabledForeground": p["disabled"],
        "errorForeground": p["error"],
        "focusBorder": p["focus"],
        "contrastBorder": p["borderDim"] if hc else "#00000000",
        "selection.background": a(p["func"], "60"),
        "icon.foreground": p["fg"],
        "widget.shadow": "#00000080",
        "widget.border": p["border"],
        "sash.hoverBorder": A,
        "textLink.foreground": p["link"],
        "textLink.activeForeground": A,
        "textPreformat.foreground": p["fg"],
        "textBlockQuote.background": p["bg2"],
        "textBlockQuote.border": A,
        "textCodeBlock.background": p["bg2"],
        "textSeparator.foreground": p["border"],
        "editor.background": p["bg"],
        "editor.foreground": p["fg"],
        "editorCursor.foreground": A,
        "editor.lineHighlightBackground": p["line"],
        "editor.lineHighlightBorder": "#000000" if hc else "#00000000",
        "editor.selectionBackground": a(p["func"], "50" if hc else "40"),
        "editor.inactiveSelectionBackground": a(p["func"], "26" if hc else "1f"),
        "editor.selectionHighlightBackground": a(p["func"], "26"),
        "editor.wordHighlightBackground": a(p["type"], "1f"),
        "editor.wordHighlightStrongBackground": a(p["type"], "33"),
        "editor.findMatchBackground": a(p["number"], "40" if hc else "33"),
        "editor.findMatchBorder": p["number"],
        "editor.findMatchHighlightBackground": a(p["number"], "1a"),
        "editor.findRangeHighlightBackground": a(p["line"], "80"),
        "editor.rangeHighlightBackground": "#ffffff0a",
        "editor.hoverHighlightBackground": "#ffffff14",
        "editor.foldBackground": a(p["bg2"], "b4"),
        "editorLineNumber.foreground": p["muted"],
        "editorLineNumber.activeForeground": A if hc else p["fgBright"],
        "editorIndentGuide.background1": p["borderDim"] if hc else p["border"],
        "editorIndentGuide.activeBackground1": A if hc else a(A, "60"),
        "editorWhitespace.foreground": p["borderDim"] if hc else p["border"],
        "editorRuler.foreground": p["borderDim"] if hc else p["borderDim"],
        "editorCodeLens.foreground": p["desc"],
        "editorLink.activeForeground": A,
        "editorBracketMatch.background": "#00000000" if hc else a(A, "1f"),
        "editorBracketMatch.border": p["focus"] if hc else A,
        "editorBracketHighlight.foreground1": A,
        "editorBracketHighlight.foreground2": p["number"],
        "editorBracketHighlight.foreground3": p["func"],
        "editorBracketHighlight.foreground4": p["type"],
        "editorBracketHighlight.foreground5": p["string"],
        "editorBracketHighlight.foreground6": p["corium"],
        "editorBracketHighlight.unexpectedBracket.foreground": p["error"],
        "editorInlayHint.foreground": p["desc"],
        "editorInlayHint.background": p["bg2"],
        "editorGhostText.foreground": p["muted"],
        "editorError.foreground": p["error"],
        "editorWarning.foreground": p["warning"],
        "editorInfo.foreground": p["info"],
        "editorHint.foreground": p["hint"],
        "problemsErrorIcon.foreground": p["error"],
        "problemsWarningIcon.foreground": p["warning"],
        "problemsInfoIcon.foreground": p["info"],
        "editorGutter.background": p["bg"],
        "editorGutter.addedBackground": p["added"],
        "editorGutter.modifiedBackground": p["warning"],
        "editorGutter.deletedBackground": p["error"],
        "editorGutter.foldingControlForeground": p["op"],
        "editorOverviewRuler.border": "#00000000",
        "editorOverviewRuler.errorForeground": p["error"],
        "editorOverviewRuler.warningForeground": p["warning"],
        "editorOverviewRuler.infoForeground": p["info"],
        "editorOverviewRuler.addedForeground": a(p["added"], "99"),
        "editorOverviewRuler.modifiedForeground": a(p["warning"], "99"),
        "editorOverviewRuler.deletedForeground": a(p["error"], "99"),
        "editorOverviewRuler.findMatchForeground": a(p["number"], "99"),
        "editorOverviewRuler.selectionHighlightForeground": a(p["func"], "66"),
        "editorWidget.background": p["widget"],
        "editorWidget.border": p["border"],
        "editorSuggestWidget.background": p["widget"],
        "editorSuggestWidget.border": p["border"],
        "editorSuggestWidget.foreground": p["fg"],
        "editorSuggestWidget.highlightForeground": A,
        "editorSuggestWidget.focusHighlightForeground": p["number"],
        "editorSuggestWidget.selectedBackground": a(A, "40" if hc else "30"),
        "editorSuggestWidget.selectedForeground": p["fgBright"],
        "editorHoverWidget.background": p["widget"],
        "editorHoverWidget.border": p["border"],
        "editorStickyScroll.background": p["bg2"],
        "editorStickyScrollHover.background": p["hover"] if not hc else "#000000",
        "diffEditor.insertedTextBackground": a(p["added"], "1f"),
        "diffEditor.removedTextBackground": a(p["error"], "1f"),
        "diffEditor.insertedLineBackground": a(p["added"], "0f"),
        "diffEditor.removedLineBackground": a(p["error"], "12"),
        "scrollbar.shadow": "#00000000",
        "scrollbarSlider.background": a(p["border"], "66" if hc else "50"),
        "scrollbarSlider.hoverBackground": a(A, "99" if hc else "50"),
        "scrollbarSlider.activeBackground": A if hc else a(A, "80"),
        "activityBar.background": p["bg3"],
        "activityBar.foreground": p["fgBright"],
        "activityBar.inactiveForeground": p["muted"],
        "activityBar.border": p["borderDim"],
        "activityBar.activeBorder": p["activeBorder"],
        "activityBarBadge.background": p["accentBtn"],
        "activityBarBadge.foreground": "#ffffff",
        "sideBar.background": p["bg2"],
        "sideBar.foreground": p["fg"],
        "sideBar.border": p["borderDim"],
        "sideBarTitle.foreground": p["fgBright"],
        "sideBarSectionHeader.background": p["bg2"],
        "sideBarSectionHeader.foreground": A,
        "sideBarSectionHeader.border": p["borderDim"],
        "list.activeSelectionBackground": a(A, "40" if hc else "30"),
        "list.activeSelectionForeground": p["fgBright"],
        "list.inactiveSelectionBackground": p["inactiveSel"],
        "list.inactiveSelectionForeground": p["fgBright"],
        "list.hoverBackground": p["hover"],
        "list.hoverForeground": p["fgBright"],
        "list.focusOutline": p["focus"],
        "list.highlightForeground": A,
        "list.errorForeground": p["error"],
        "list.warningForeground": p["warning"],
        "tree.indentGuidesStroke": p["border"],
        "editorGroupHeader.tabsBackground": p["bg2"],
        "editorGroupHeader.tabsBorder": p["borderDim"],
        "editorGroup.border": p["borderDim"],
        "tab.activeBackground": p["bg"],
        "tab.activeForeground": p["fgBright"],
        "tab.activeBorderTop": A,
        "tab.activeBorder": p["bg"],
        "tab.inactiveBackground": p["bg2"],
        "tab.inactiveForeground": p["tabInactive"],
        "tab.hoverBackground": p["hover"],
        "tab.hoverForeground": p["fg"],
        "tab.border": p["borderDim"],
        "tab.unfocusedActiveForeground": p["fg"],
        "tab.unfocusedActiveBorderTop": p["accentDim"] if hc else "#4a1839",
        "tab.activeModifiedBorder": p["number"],
        "breadcrumb.foreground": p["tabInactive"],
        "breadcrumb.focusForeground": p["fgBright"],
        "breadcrumb.activeSelectionForeground": A,
        "breadcrumbPicker.background": p["widget"],
        "titleBar.activeBackground": p["bg3"],
        "titleBar.activeForeground": p["fg"],
        "titleBar.inactiveBackground": p["bg3"],
        "titleBar.inactiveForeground": p["muted"],
        "titleBar.border": p["borderDim"],
        "statusBar.background": p["bg3"],
        "statusBar.foreground": A,
        "statusBar.border": p["borderDim"],
        "statusBar.noFolderBackground": p["bg3"],
        "statusBar.debuggingBackground": p["accentBtn"],
        "statusBar.debuggingForeground": "#ffffff",
        "statusBarItem.hoverBackground": p["hover"] if not hc else "#ffffff1f",
        "statusBarItem.remoteBackground": p["accentBtn"],
        "statusBarItem.remoteForeground": "#ffffff",
        "statusBarItem.errorForeground": p["error"],
        "statusBarItem.warningForeground": p["warning"],
        "panel.background": p["term"],
        "panel.border": p["border"] if hc else p["border"],
        "panelTitle.activeForeground": A,
        "panelTitle.activeBorder": A,
        "panelTitle.inactiveForeground": p["tabInactive"],
        "terminal.background": p["term"],
        "terminal.foreground": p["fg"],
        "terminalCursor.foreground": A,
        "terminal.selectionBackground": a(p["func"], "55" if hc else "40"),
    }
    ansi = HC_ANSI if hc else DARK_ANSI
    for k, v in ansi.items():
        c[f"terminal.ansi{k}"] = v
    c.update({
        "input.background": p["bg3"],
        "input.foreground": p["fgBright"],
        "input.border": p["border"],
        "input.placeholderForeground": p["muted"],
        "inputOption.activeBorder": p["focus"],
        "inputOption.activeBackground": a(A, "30"),
        "inputValidation.errorBackground": p["bg3"] if hc else "#1f0d12",
        "inputValidation.errorBorder": p["error"],
        "inputValidation.warningBackground": p["bg3"] if hc else "#1f1a0d",
        "inputValidation.warningBorder": p["warning"],
        "inputValidation.infoBackground": p["bg3"] if hc else "#0d1824",
        "inputValidation.infoBorder": p["info"],
        "dropdown.background": p["widget"],
        "dropdown.border": p["border"],
        "dropdown.foreground": p["fgBright"],
        "button.background": p["accentBtn"],
        "button.foreground": "#ffffff",
        "button.hoverBackground": "#c43a96" if hc else "#d64aa8",
        "button.secondaryBackground": p["bg3"] if hc else p["border"],
        "button.secondaryForeground": p["fgBright"],
        "button.secondaryHoverBackground": "#ffffff1f" if hc else "#30343f",
        "checkbox.background": p["bg3"],
        "checkbox.border": p["border"] if hc else p["muted"],
        "checkbox.foreground": A,
        "badge.background": p["accentBtn"],
        "badge.foreground": "#ffffff",
        "progressBar.background": p["focus"] if hc else A,
        "quickInput.background": p["widget"],
        "quickInput.foreground": p["fgBright"],
        "quickInputList.focusBackground": a(A, "40" if hc else "30"),
        "quickInputList.focusForeground": p["fgBright"],
        "pickerGroup.foreground": A,
        "pickerGroup.border": p["border"],
        "keybindingLabel.background": p["bg3"] if hc else p["line"],
        "keybindingLabel.foreground": p["fg"],
        "keybindingLabel.border": p["border"],
        "keybindingLabel.bottomBorder": p["border"],
        "menu.background": p["widget"],
        "menu.foreground": p["fg"],
        "menu.selectionBackground": a(A, "40" if hc else "30"),
        "menu.selectionForeground": p["fgBright"],
        "menu.separatorBackground": p["border"],
        "menu.border": p["border"],
        "notifications.background": p["widget"],
        "notifications.foreground": p["fg"],
        "notifications.border": p["border"],
        "notificationCenterHeader.background": p["widget"],
        "notificationsErrorIcon.foreground": p["error"],
        "notificationsWarningIcon.foreground": p["warning"],
        "notificationsInfoIcon.foreground": p["info"],
        "gitDecoration.addedResourceForeground": p["added"],
        "gitDecoration.untrackedResourceForeground": p["added"],
        "gitDecoration.modifiedResourceForeground": p["warning"],
        "gitDecoration.deletedResourceForeground": p["error"],
        "gitDecoration.renamedResourceForeground": p["info"],
        "gitDecoration.conflictingResourceForeground": p["corium"],
        "gitDecoration.ignoredResourceForeground": p["muted"],
        "gitDecoration.stageModifiedResourceForeground": p["warning"],
        "peekView.border": A,
        "peekViewTitle.background": p["bg2"],
        "peekViewTitleLabel.foreground": p["fgBright"],
        "peekViewTitleDescription.foreground": p["desc"],
        "peekViewEditor.background": p["bg2"],
        "peekViewEditor.matchHighlightBackground": a(p["number"], "33"),
        "peekViewResult.background": p["bg3"],
        "peekViewResult.selectionBackground": a(A, "40" if hc else "30"),
        "peekViewResult.matchHighlightBackground": a(p["number"], "33"),
        "minimap.background": p["bg"],
        "minimap.selectionHighlight": a(p["func"], "66"),
        "minimap.findMatchHighlight": a(p["number"], "66"),
        "minimap.errorHighlight": p["error"],
        "minimap.warningHighlight": p["warning"],
        "minimapGutter.addedBackground": p["added"],
        "minimapGutter.modifiedBackground": p["warning"],
        "minimapGutter.deletedBackground": p["error"],
        "debugToolBar.background": p["widget"],
        "editor.stackFrameHighlightBackground": a(p["number"], "1a"),
        "editor.focusedStackFrameHighlightBackground": a(A, "26"),
        "debugIcon.breakpointForeground": p["error"],
        "welcomePage.tileBackground": p["bg2"],
        "walkThrough.embeddedEditorBackground": p["bg2"],
        "menubar.selectionBackground": a(A, "40" if hc else "30"),
        "menubar.selectionForeground": p["fgBright"],
        "notificationLink.foreground": p["link"],
        "extensionButton.prominentBackground": p["accentBtn"],
        "extensionButton.prominentHoverBackground": "#c43a96" if hc else "#d64aa8",
    })
    if hc:
        F = p["focus"]
        c.update({
            "contrastActiveBorder": F,
            "editor.selectionHighlightBorder": p["func"],
            "editor.wordHighlightBorder": p["type"],
            "editor.wordHighlightStrongBorder": p["type"],
            "editor.findMatchHighlightBorder": p["number"],
            "editor.rangeHighlightBorder": p["border"],
            "editorGhostText.border": p["borderDim"],
            "editorError.border": a(p["error"], "99"),
            "editorWarning.border": a(p["warning"], "99"),
            "editorStickyScroll.border": p["border"],
            "diffEditor.insertedTextBorder": a(p["added"], "99"),
            "diffEditor.removedTextBorder": a(p["error"], "99"),
            "diffEditor.border": p["border"],
            "activityBar.activeFocusBorder": F,
            "list.focusAndSelectionOutline": F,
            "list.inactiveFocusOutline": p["border"],
            "button.border": A,
            "menu.selectionBorder": F,
            "menubar.selectionBorder": F,
            "peekViewEditor.matchHighlightBorder": F,
        })
    return c


DARK_ANSI = dict(
    Black="#0f1015", Red="#ff5468", Green="#6ff2a4", Yellow="#ffd166",
    Blue="#5cb6ff", Magenta="#ff5fc8", Cyan="#7ff0ff", White="#d0d5e0",
    BrightBlack="#6b7389", BrightRed="#ff8494", BrightGreen="#a3f8c5",
    BrightYellow="#ffe08a", BrightBlue="#8fd0ff", BrightMagenta="#ff8ad8",
    BrightCyan="#b0f6ff", BrightWhite="#ffffff",
)
HC_ANSI = dict(
    Black="#000000", Red="#ff8494", Green="#8dffbe", Yellow="#ffe08a",
    Blue="#8fd0ff", Magenta="#ff8ad8", Cyan="#a6f6ff", White="#f0f2f7",
    BrightBlack="#b0b8c8", BrightRed="#ffadb8", BrightGreen="#bfffd9",
    BrightYellow="#fff0b8", BrightBlue="#c2e5ff", BrightMagenta="#ffb8e8",
    BrightCyan="#d1faff", BrightWhite="#ffffff",
)

# tokenColors: rule name in Color theme -> (new name, palette role)
TOKEN_MAP = {
    "Comments": (None, "comment"),
    "Number prefixes and suffixes": (None, "numberDim"),
    "Doc comment tags": (None, "accentDim"),
    "Comment tags: FIXME, BUG, XXX": (None, "error"),
    "Comment tags: WARNING, HACK, SAFETY": (None, "warning"),
    "Comment tags: TODO": (None, "accent"),
    "Comment tags: NOTE, INFO": (None, "info"),
    "Keywords and storage (accent)": ("Keywords and storage (plasma magenta)", "accent"),
    "Word operators (new, delete, sizeof, as)": (None, "accent"),
    "Preprocessor directives (dim accent)": ("Preprocessor directives (cooled plasma)", "accentDim"),
    "Macros, attributes, decorators (decay orange)": ("Macros, attributes, decorators (corium orange)", "corium"),
    "Symbol operators": (None, "op"),
    "Punctuation": (None, "op"),
    "Strings": ("Strings (xenon lavender)", "string"),
    "Escapes and placeholders (uranium glass)": ("Escapes and placeholders (Cherenkov flash)", "escape"),
    "Regex": (None, "escape"),
    "Numbers and constants (ion violet)": ("Numbers and constants (sodium gold)", "number"),
    "Types (hazard amber)": ("Types (tritium green)", "type"),
    "Namespaces (brass)": ("Namespaces (trinitite)", "ns"),
    "Rust lifetimes": (None, "ns"),
    "Type parameters": (None, "type"),
    "Functions (coolant teal)": ("Functions (bremsstrahlung blue)", "func"),
    "Variables": (None, "fg"),
    "Parameters": (None, "fg"),
    "Properties and members": (None, "prop"),
    "Tags (HTML/XML)": (None, "accent"),
    "Tag attributes": (None, "type"),
    "JSON / YAML / TOML keys": (None, "func"),
    "Markdown headings": (None, "accent"),
    "Markdown bold": (None, "number"),
    "Markdown italic": (None, "type"),
    "Markdown code": (None, "string"),
    "Markdown links": (None, "link"),
    "Markdown quotes and lists": (None, "comment"),
    "Diff inserted": (None, "added"),
    "Diff deleted": (None, "error"),
    "Diff changed": (None, "warning"),
    "Invalid": (None, "error"),
    "Deprecated": (None, "op"),
}


def tokens(p, hc):
    out = []
    for rule in copy.deepcopy(base["tokenColors"]):
        new_name, role = TOKEN_MAP[rule["name"]]
        if new_name:
            rule["name"] = new_name
        rule["settings"]["foreground"] = p[role]
        out.append(rule)
    return out


def semantic(p, hc):
    kw = {"foreground": p["accent"], "bold": True} if hc else p["accent"]
    return {
        "keyword": kw, "builtinType": kw, "selfKeyword": kw, "boolean": kw,
        "macro": p["corium"], "decorator": p["corium"], "attribute": p["corium"],
        "lifetime": {"foreground": p["ns"], "italic": True},
        "namespace": p["ns"],
        **{k: p["type"] for k in ("type", "class", "struct", "enum", "interface", "concept")},
        "typeParameter": {"foreground": p["type"], "italic": True},
        "function": {"foreground": p["func"], "bold": True},
        "method": {"foreground": p["func"], "bold": True},
        "variable": p["fg"],
        "variable.readonly": p["number"],
        "variable.static": p["prop"],
        "parameter": {"foreground": p["fg"], "italic": True},
        "property": p["prop"],
        "enumMember": p["number"],
        "number": p["number"],
        "string": p["string"],
        "escapeSequence": p["escape"],
        "formatSpecifier": p["escape"],
        "comment": {"foreground": p["comment"], "italic": True},
        "operator": p["op"],
        "*.mutable": {"bold": True, "italic": True},
        "*.deprecated": {"strikethrough": True},
    }


def build(name, p, hc):
    return {
        "$schema": "vscode://schemas/color-theme",
        "name": name,
        "type": "hc" if hc else "dark",
        "semanticHighlighting": True,
        "colors": colors(p, hc),
        "tokenColors": tokens(p, hc),
        "semanticTokenColors": semantic(p, hc),
    }


# ---------------------------------------------------------------- contrast
def lum(h):
    rgb = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    rgb = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in rgb]
    return 0.2126 * rgb[0] + 0.7152 * rgb[1] + 0.0722 * rgb[2]


def ratio(f, b):
    l1, l2 = sorted((lum(f), lum(b)), reverse=True)
    return (l1 + 0.05) / (l2 + 0.05)


for fname, title, pal, hc in [
    ("criticality-fusion-theme.json", "Criticality Fusion", DARK, False),
    ("criticality-fusion-high-contrast-theme.json", "Criticality Fusion High Contrast", HC, True),
]:
    theme = build(title, pal, hc)
    with open(f"{REPO}/themes/{fname}", "w") as fh:
        json.dump(theme, fh, indent=4)
        fh.write("\n")
    print(f"\n{title}: {len(theme['colors'])} colors")
    for role in ("fg", "comment", "op", "accent", "accentDim", "func", "type", "string",
                 "number", "corium", "escape", "ns", "error", "muted"):
        print(f"  {role:10} {pal[role]}  bg {ratio(pal[role], pal['bg']):5.2f}"
              f"  line {ratio(pal[role], pal['line']):5.2f}  term {ratio(pal[role], pal['term']):5.2f}")
