"""Render the labeled block-and-coefficient illustration using Pillow."""
from math import cos, log, pi, sin
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

WIDTH, HEIGHT = 740, 345
GREEN, RUST, INK = "#086e62", "#b84c29", "#102e34"


def frame(index):
    canvas = Image.new("RGB", (WIDTH, HEIGHT), "#f9f6ec")
    draw = ImageDraw.Draw(canvas)
    title = ImageFont.load_default(size=24)
    caption = ImageFont.load_default(size=16)
    draw.text((20, 12), "One return per block", fill=INK, font=title)
    draw.text((20, 46), "Bar height = log(weight)", fill=INK, font=caption)
    angle = -0.35 + 0.54 * sin(index * 2 * pi / 48)
    selected = []
    for k in [3, 2, 1]:
        depth = (k - 2) * 82
        base = 218 + depth * 0.6
        spacing = 53 * cos(angle)
        start = 378 - k * spacing + depth * sin(angle)
        draw.line((start - 9, base + 4, start + 2 * k * spacing + 14, base + 4),
                  fill="#c3d4cc", width=2)
        draw.text((start - 32, base + 4), f"B{k}", fill=INK, font=caption)
        for step in range(2 * k + 1):
            n = k * k + step
            x = start + step * spacing
            y = base - (2 * k - step) * log(2 * k + 2) * 6
            is_selected = n in {5, 7}
            color = RUST if is_selected else GREEN if k == 2 else "#96ad9f"
            draw.line((x, base, x, y - 5), fill=color, width=6 if is_selected else 4)
            if is_selected:
                draw.text((x - 4, base + 8), str(n), fill=RUST, font=caption)
                selected.append((x, y - 5))
    (x0, y0), (x1, y1) = selected
    midx, midy = (x0 + x1) / 2, min(y0, y1) - 66
    curve = []
    for i in range(25):
        t = i / 24
        u = 1 - t
        curve.append((u*u*x0 + 2*u*t*midx + t*t*x1, u*u*y0 + 2*u*t*midy + t*t*y1))
    draw.line(curve, fill=RUST, width=3)
    draw.text((20, 310), "Times 5 and 7: a joint visit requires 36 < 2!, which fails.", fill=INK, font=caption)
    return canvas


if __name__ == "__main__":
    frames = [frame(step) for step in range(48)]
    frames[0].save(Path(__file__).with_name("construction.gif"), save_all=True,
                   append_images=frames[1:], duration=85, loop=0, optimize=True)
