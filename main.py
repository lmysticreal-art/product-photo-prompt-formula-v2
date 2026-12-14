#!/usr/bin/env python3
"""Writes the contest entry to /output/entry.txt (or $OUTPUT_DIR/entry.txt)."""
import os

ENTRY = """PRODUCT PHOTO FORMULA. Swap only [PRODUCT] + [COLOR]; lock all else.
Template: "[PRODUCT] in [COLOR], centered, seamless matte backdrop #F4F1EA, 60x90cm softbox 45 degrees camera-left, 1m away, white bounce card camera-right, 4:1 light ratio, 5500K, camera 30 degrees above, turned 15 degrees, 85mm lens, f8, ISO 100, sharp label, soft shadow falling right, premium minimal catalog style, no props, no hands, no added text, square 1:1 crop, fills 70 percent of frame."
Example: "glass perfume bottle in amber, centered, #F4F1EA backdrop, softbox 45 degrees left, bounce right, camera 30 degrees above, 85mm f8, sharp gold label, shadow right, premium minimal catalog style."
QC proof: reject if label unreadable, amber shifts orange, shadow falls left, backdrop not #F4F1EA."""


def main() -> None:
    os.umask(0o022)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)
    print(f"wrote {path}: {len(ENTRY)} chars, {len(ENTRY.split())} words")


if __name__ == "__main__":
    main()
