<!-- https://raw.githubusercontent.com/taksyon/criticality-vscode-theme/main
-->

# Criticality

A color theme with a nuclear reactor vibe.

## Criticality Color

![Criticality Color overview](https://raw.githubusercontent.com/taksyon/criticality-vscode-theme/main/images/criticality-color-hero.png)

## Criticality Mono Red

![Criticality Mono Red overview](https://raw.githubusercontent.com/taksyon/criticality-vscode-theme/main/images/criticality-hero-shot.png)

## Screenshots

![C++ in Criticality](https://raw.githubusercontent.com/taksyon/criticality-vscode-theme/main/images/crit-color.png)

![C++ in Criticality](https://raw.githubusercontent.com/taksyon/criticality-vscode-theme/main/images/crit-color-1.png)

## Installation

**From VS Code:** open the Extensions view (`Ctrl+Shift+X`), search for **Criticality**, and select **Install**.

**From the command line:**

```sh
code --install-extension taksyon.criticality-theme
```

## Comment tags

Tags in comments are highlighted in bold, in every variant:

| Tag                                               | Color (Color / Fusion)         |
| ------------------------------------------------- | ------------------------------ |
| `FIXME`, `BUG`, `XXX`                             | Error red                      |
| `WARNING`, `WARN`, `HACK`, `SAFETY`, `DEPRECATED` | Warning amber / gold           |
| `TODO`                                            | Coolant teal / plasma magenta  |
| `NOTE`, `INFO`, `IDEA`, `REVIEW`                  | Info blue                      |

Tags must be uppercase. An optional `(name)` and colon are included, as in `TODO(dylan):`. This works in most languages, including C, C++, Rust, Python, JS/TS, Go, shell, Nix, TOML, YAML and JSONC.

## Palette

Both variants share the same base:

| Role                    | Hex       |
| ----------------------- | --------- |
| Background              | `#050505` |
| Foreground              | `#c9d1d9` |
| Accent red              | `#ff474c` |
| Strings (Mono Red)      | `#afd6ff` |
| Brushed steel (borders) | `#30363d` |
| Comments                | `#6e7681` |

**Criticality Color** adds:

| Name            | Hex       | Used for                                       |
| --------------- | --------- | ---------------------------------------------- |
| Control-rod red | `#cc3a3e` | Preprocessor directives, doc comment tags      |
| Cherenkov blue  | `#6c8cff` | Links, info, git renamed                       |
| Coolant teal    | `#4fd8c4` | Functions, methods, JSON/YAML keys             |
| Hazard amber    | `#ffb547` | Types, classes, warnings, git modified         |
| Ion violet      | `#b48cff` | Numbers, constants, enum members, type params  |
| Uranium glass   | `#a3e635` | Escapes, regex, format specifiers, git added   |
| Decay orange    | `#ff8f4a` | Macros, attributes, decorators, git conflicts  |
| Brass           | `#c9a36b` | Namespaces, Rust lifetimes                     |
| Yellowcake      | `#e6d49a` | Strings, Markdown code (replaces `#afd6ff`)    |

**Criticality High Contrast Black** is Criticality High Contrast with every surface (editor, sidebar, panels, widgets, menus) set to pure black `#000000`, for OLED screens.

**Criticality Fusion** is a separate palette built around a tokamak, on a graphite background instead of OLED black:

| Name                | Hex       | Used for                                         |
| ------------------- | --------- | ------------------------------------------------ |
| Graphite moderator  | `#0f1015` | Editor background (terminal `#050608`)           |
| Tokamak plasma      | `#ff5fc8` | Keywords, tags, Markdown headings, UI accent     |
| Cooled plasma       | `#c94a9e` | Preprocessor directives, doc comment tags        |
| Bremsstrahlung blue | `#5cb6ff` | Functions, methods, JSON/YAML keys, selection    |
| Tritium green       | `#6ff2a4` | Types, classes, type params, git added           |
| Xenon lavender      | `#c4b5ff` | Strings, Markdown code                           |
| Sodium D-line gold  | `#ffd166` | Numbers, constants, enum members, warnings       |
| Corium orange       | `#ff8a50` | Macros, attributes, decorators, git conflicts    |
| Cherenkov flash     | `#7ff0ff` | Escapes, regex, format specifiers                |
| Trinitite           | `#8fb39a` | Namespaces, Rust lifetimes                       |
| SCRAM red           | `#ff5468` | Errors, git deleted                              |
| Lead shielding      | `#767e95` | Comments                                         |

**Criticality Fusion High Contrast** uses brighter versions of the Fusion colors on a grey background (`#1f2025`), with a pure black highlight on the cursor line.

<!-- Update this table if you change any colors -->

## Feedback

Found a token that looks wrong? [Open an issue](https://github.com/taksyon/criticality-vscode-theme/issues) with a screenshot and, if you can, the output of **Developer: Inspect Editor Tokens and Scopes** for that token.

## License

[MIT](LICENSE) © taksyon
