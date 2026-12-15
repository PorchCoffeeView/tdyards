"""Cover art for the Café Parlé feed: a cup whose steam is a speech bubble.

Shapes are drawn with cairo, type is set with Pillow. Writes
  build/cover.jpg      1400 x 1400, for the feed (Apple's minimum size)
  build/cover-600.jpg  600 x 600, embedded in each MP3
"""
import math
import os

import cairocffi as cairo
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.abspath(__file__))
S = 1400
CREAM, NAVY, RED, COFFEE = "#F4E9DA", "#1F2D4D", "#C8452F", "#6B4A35"
FONTS = "/usr/share/fonts/truetype/google-fonts"


def rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, S, S)
c = cairo.Context(surface)
c.set_source_rgb(*rgb(CREAM))
c.paint()


def ellipse(cx, cy, rx, ry):
    c.save()
    c.translate(cx, cy)
    c.scale(rx, ry)
    c.arc(0, 0, 1, 0, 2 * math.pi)
    c.restore()


def rounded(x, y, w, h, r):
    c.new_sub_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    c.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
    c.close_path()


# speech bubble (the "steam"), with its tail pointing down into the cup
c.set_source_rgb(*rgb(RED))
rounded(300, 150, 800, 300, 70)
c.fill()
c.move_to(620, 440)
c.line_to(790, 440)
c.line_to(690, 560)
c.close_path()
c.fill()

# saucer
c.set_source_rgb(*rgb(NAVY))
ellipse(700, 850, 330, 40)
c.fill()

# handle (behind the body)
c.set_line_width(34)
c.arc(915, 705, 72, -math.pi / 2.2, math.pi / 1.7)
c.stroke()

# cup body
c.move_to(480, 610)
c.line_to(920, 610)
c.curve_to(920, 740, 880, 835, 820, 835)
c.line_to(580, 835)
c.curve_to(520, 835, 480, 740, 480, 610)
c.close_path()
c.fill()

# rim and coffee
c.set_source_rgb(*rgb(CREAM))
ellipse(700, 610, 220, 30)
c.fill()
c.set_source_rgb(*rgb(NAVY))
c.set_line_width(12)
ellipse(700, 610, 220, 30)
c.stroke()
c.set_source_rgb(*rgb(COFFEE))
ellipse(700, 613, 190, 20)
c.fill()

img = Image.frombuffer("RGBA", (S, S), bytes(surface.get_data()), "raw", "BGRA", 0, 1).convert("RGB")
d = ImageDraw.Draw(img)


def font(file, size, variation=None):
    f = ImageFont.truetype(f"{FONTS}/{file}", size)
    if variation:
        f.set_variation_by_name(variation)
    return f


def centered(text, y, f, fill, tracking=0):
    if tracking:
        widths = [d.textlength(ch, font=f) for ch in text]
        x = (S - (sum(widths) + tracking * (len(text) - 1))) / 2
        for ch, w in zip(text, widths):
            d.text((x, y), ch, font=f, fill=fill)
            x += w + tracking
    else:
        d.text(((S - d.textlength(text, font=f)) / 2, y), text, font=f, fill=fill)


centered("Bonjour !", 205, font("Lora-Italic-Variable.ttf", 150, "Bold Italic"), CREAM)
centered("Café Parlé", 915, font("Lora-Variable.ttf", 230, "Bold"), NAVY)
centered("FRENCH YOU SAY OUT LOUD", 1225, font("ofl/montserrat/Montserrat[wght].ttf", 50, "SemiBold"), RED, tracking=9)

os.makedirs(f"{ROOT}/build", exist_ok=True)
img.save(f"{ROOT}/build/cover.jpg", quality=90, dpi=(72, 72))
img.resize((600, 600), Image.LANCZOS).save(f"{ROOT}/build/cover-600.jpg", quality=86, dpi=(72, 72))
print("cover:", os.path.getsize(f"{ROOT}/build/cover.jpg") // 1024, "KB;", os.path.getsize(f"{ROOT}/build/cover-600.jpg") // 1024, "KB")
