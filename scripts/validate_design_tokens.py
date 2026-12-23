#!/usr/bin/env python3
"""Validate required design-token structure and baseline text contrast."""
import json
import re
import sys
from pathlib import Path

TOKEN_FILE = Path("design-system/tokens/tokens.json")
REQUIRED_COLORS = (
    "canvas", "surface", "text", "text-muted", "border",
    "primary", "on-primary", "focus", "success", "warning", "danger",
)
HEX = re.compile(r"^#[0-9A-Fa-f]{6}$")


def rgb(value):
    if not isinstance(value, str) or not HEX.fullmatch(value):
        raise ValueError(f"Expected six-digit hex colour, got {value!r}")
    return tuple(int(value[i:i + 2], 16) / 255 for i in (1, 3, 5))


def luminance(value):
    channels = []
    for channel in rgb(value):
        channels.append(channel / 12.92 if channel <= 0.04045 else ((channel + 0.055) / 1.055) ** 2.4)
    return 0.2126 * channels[0] + 0.7152 * channels[1] + 0.0722 * channels[2]


def contrast(foreground, background):
    lighter, darker = sorted((luminance(foreground), luminance(background)), reverse=True)
    return (lighter + 0.05) / (darker + 0.05)


def main():
    data = json.loads(TOKEN_FILE.read_text(encoding="utf-8"))
    errors = []
    colors = data.get("color", {})
    for key in REQUIRED_COLORS:
        if key not in colors:
            errors.append(f"Missing color token: {key}")
        else:
            try:
                rgb(colors[key])
            except ValueError as exc:
                errors.append(f"{key}: {exc}")

    for group in ("spacing", "radius", "typography", "breakpoints", "accessibility"):
        if not isinstance(data.get(group), dict) or not data[group]:
            errors.append(f"Missing or empty token group: {group}")

    if not errors:
        threshold = float(data["accessibility"]["minimum-text-contrast"])
        for foreground, background, label in (
            (colors["text"], colors["canvas"], "text on canvas"),
            (colors["text-muted"], colors["canvas"], "muted text on canvas"),
            (colors["on-primary"], colors["primary"], "on-primary on primary"),
        ):
            ratio = contrast(foreground, background)
            print(f"{label}: {ratio:.2f}:1")
            if ratio < threshold:
                errors.append(f"{label} contrast {ratio:.2f}:1 is below {threshold:.1f}:1")

    if errors:
        print("Design-token validation FAILED:")
        for error in errors:
            print(f"- {error}")
        return 1

    print("Design-token structure and baseline contrast checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
