#!/usr/bin/env python3
"""Generate Criticality High Contrast Black from Criticality High Contrast.

Every opaque near-black surface background becomes pure #000000. Accent
backgrounds (buttons, badges), translucent overlays (selection, hover tints)
and hover states are kept as they are. Rerun after editing the High Contrast
theme:  python3 tools/gen_hc_black.py .
"""
import json
import sys

REPO = sys.argv[1] if len(sys.argv) > 1 else "."
SRC = f"{REPO}/themes/criticality-high-contrast-theme.json"
DST = f"{REPO}/themes/criticality-high-contrast-black-theme.json"

theme = json.load(open(SRC))
theme["name"] = "Criticality High Contrast Black"


def is_dark_surface(value):
    """Opaque, neutral grey, and no brighter than #202020."""
    h = value.lstrip("#").lower()
    if len(h) == 8 and h[6:] != "ff":
        return False
    if len(h) not in (6, 8):
        return False
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return max(r, g, b) <= 0x20 and max(r, g, b) - min(r, g, b) <= 4


changed = []
for key, value in theme["colors"].items():
    is_bg = key.lower().endswith("background") or key == "tab.activeBorder"
    if is_bg and "hover" not in key.lower() and is_dark_surface(value) and value != "#000000":
        theme["colors"][key] = "#000000"
        changed.append(f"{key}: {value}")

with open(DST, "w") as fh:
    json.dump(theme, fh, indent=4, ensure_ascii=False)
    fh.write("\n")

print(f"{len(changed)} backgrounds set to #000000:")
for line in changed:
    print("  " + line)
