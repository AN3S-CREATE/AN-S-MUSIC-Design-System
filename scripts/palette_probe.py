"""Sample exact pixel HEX values from character reference PNGs.

Use this during the palette-freeze stage of docs/main_prompt.md. Values are read
straight from pixel data without quantisation, so every reported HEX is exact.
"""

from __future__ import annotations

import argparse
import sys
from collections import Counter
from pathlib import Path

from PIL import Image


def parse_box(value: str | None) -> tuple[int, int, int, int] | None:
    if not value:
        return None
    parts = [int(part.strip()) for part in value.split(",")]
    if len(parts) != 4:
        raise argparse.ArgumentTypeError("--box requires x1,y1,x2,y2")
    return parts[0], parts[1], parts[2], parts[3]


def to_hex(rgba: tuple[int, ...]) -> str:
    if len(rgba) == 4 and rgba[3] != 255:
        return "#" + "".join(f"{channel:02x}" for channel in rgba)
    return "#" + "".join(f"{channel:02x}" for channel in rgba[:3])


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("image", type=Path, help="Path to a reference PNG")
    parser.add_argument("--point", help="Sample a single pixel as x,y")
    parser.add_argument("--box", help="Restrict sampling to x1,y1,x2,y2")
    parser.add_argument("--top", type=int, default=12, help="Number of dominant exact colours")
    args = parser.parse_args(argv)

    if not args.image.is_file():
        parser.error(f"image not found: {args.image}")

    with Image.open(args.image) as image:
        rgb = image.convert("RGBA")
        if args.point:
            x, y = (int(part.strip()) for part in args.point.split(","))
            pixel = rgb.getpixel((x, y))
            print(f"{args.image.name} @ ({x},{y}) => {to_hex(pixel)}")
            return 0

        box = parse_box(args.box)
        region = rgb.crop(box) if box else rgb
        pixels = (
            region.get_flattened_data()
            if hasattr(region, "get_flattened_data")
            else region.getdata()
        )
        counts = Counter(pixels)

    total = sum(counts.values())
    print(f"source: {args.image} ({rgb.width}x{rgb.height})")
    if box:
        print(f"box: {box}")
    print(f"unique exact colours: {len(counts)} | pixels: {total}")
    for rgba, count in counts.most_common(max(1, args.top)):
        pct = 100.0 * count / total
        print(f"  {to_hex(rgba)}  {count:>10} px  {pct:6.2f}%")
    return 0


if __name__ == "__main__":
    sys.exit(main())
