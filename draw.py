#!/usr/bin/env python3
"""Draw the news-image-20261127 entry: one day of world news, 27 Nov 2026.

Layout (1024x1024): date header on top, Australia sanctions lead story in a
wide left panel, three stacked panels on the right (New Zealand election,
Hong Kong ferry, AFP cyberattack). Rendered at 3x and downscaled (LANCZOS)
for crisp text. Deterministic: no randomness, no network, no timestamps.
"""
import os
from PIL import Image, ImageDraw, ImageFont

SS = 3                      # supersample factor
W, H = 1024, 1024           # final canvas size
CW, CH = W * SS, H * SS     # working canvas size

BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
ITAL = "/usr/share/fonts/truetype/liberation/LiberationSans-Italic.ttf"

NAVY = (13, 27, 46)
NAVY2 = (24, 43, 68)
NAVY3 = (18, 35, 58)
IVORY = (244, 238, 223)
IVORY2 = (250, 246, 236)
PAPER = (255, 253, 247)
BRICK = (179, 64, 46)
BRICK_D = (138, 46, 32)
GOLD = (232, 185, 60)
GOLD_D = (201, 154, 32)
CYAN = (55, 182, 201)
CYAN_D = (28, 110, 128)
INK = (22, 32, 48)
MUTE = (96, 102, 112)
LINE = (190, 182, 164)


def f(path, size):
    return ImageFont.truetype(path, int(size * SS))


def fit(draw, text, path, size, max_w):
    """Largest font size (<= size) whose text fits max_w (final px)."""
    while size > 8:
        font = f(path, size)
        if draw.textlength(text, font=font) / SS <= max_w:
            return font
        size -= 1
    return f(path, 8)


def text(draw, xy, s, font, fill, anchor="la"):
    draw.text((xy[0] * SS, xy[1] * SS), s, font=font, fill=fill, anchor=anchor)


def rrect(draw, box, radius, **kw):
    draw.rounded_rectangle([v * SS for v in box], radius=radius * SS, **kw)


def rect(draw, box, **kw):
    draw.rectangle([v * SS for v in box], **kw)


def ellipse(draw, box, **kw):
    draw.ellipse([v * SS for v in box], **kw)


def line(draw, pts, fill, width=1):
    draw.line([(x * SS, y * SS) for x, y in pts], fill=fill, width=int(width * SS))


def badge(draw, cx, cy, r, number, fill, fg):
    ellipse(draw, (cx - r, cy - r, cx + r, cy + r), fill=fill)
    text(draw, (cx, cy), str(number), f(BOLD, r * 1.15), fg, anchor="mm")


def kicker(draw, x, y, s, fill, size=27):
    text(draw, (x, y), s, f(BOLD, size), fill, anchor="la")


def silhouette(draw, cx, top, w, h, fill):
    """Simple bust silhouette: round head over shoulder arc."""
    head_r = w * 0.30
    ellipse(draw, (cx - head_r, top, cx + head_r, top + head_r * 2), fill=fill)
    shoulder_y = top + head_r * 1.55
    draw.pieslice(
        [int((cx - w / 2) * SS), int(shoulder_y * SS),
         int((cx + w / 2) * SS), int((shoulder_y + h) * SS)],
        start=180, end=360, fill=fill)
    rect(draw, (cx - w / 2, shoulder_y + h * 0.45, cx + w / 2, top + h), fill=fill)


def draw_image():
    img = Image.new("RGB", (CW, CH), NAVY)
    d = ImageDraw.Draw(img, "RGBA")

    # ---- header: date band, ~15% of canvas ----
    rect(d, (16, 16, 1008, 150), fill=NAVY3)
    rect(d, (16, 150, 1008, 156), fill=GOLD)
    date_font = fit(d, "FRIDAY 27 NOVEMBER 2026", BOLD, 68, 940)
    text(d, (512, 62), "FRIDAY 27 NOVEMBER 2026", date_font, IVORY, anchor="ma")
    sub_font = f(BOLD, 22)
    text(d, (512, 122), "F O U R   S T O R I E S   ·   O N E   D A Y",
         sub_font, GOLD, anchor="ma")

    # ---- left panel: Australia (lead story) ----
    rrect(d, (16, 168, 508, 1008), 10, fill=IVORY)
    badge(d, 52, 208, 27, 1, BRICK, IVORY)
    kicker(d, 92, 188, "AUSTRALIA", BRICK, 34)

    # SANCTIONS stamp, slightly rotated, brick red
    stamp = Image.new("RGBA", (440 * SS, 120 * SS), (0, 0, 0, 0))
    sd = ImageDraw.Draw(stamp)
    sfont = ImageFont.truetype(BOLD, int(58 * SS))
    sd.text((220 * SS, 58 * SS), "SANCTIONS", font=sfont, fill=BRICK, anchor="mm")
    sd.rectangle([12 * SS, 8 * SS, 428 * SS, 112 * SS],
                 outline=BRICK, width=int(5 * SS))
    stamp = stamp.rotate(-5, expand=True, resample=Image.BICUBIC)
    img.paste(stamp, (int(262 * SS - stamp.width // 2),
                      int(252 * SS)), stamp)
    d = ImageDraw.Draw(img, "RGBA")

    # subline under the stamp
    text(d, (262, 402), "Two suspected Iranian agents",
         f(REG, 32), INK, anchor="ma")

    # sanction document: white sheet, text lines, blocked-payment seal
    rrect(d, (106, 448, 418, 604), 6, fill=PAPER,
          outline=LINE, width=2)
    d.polygon([(418 * SS, 448 * SS), (418 * SS, 476 * SS),
               (390 * SS, 448 * SS)], fill=LINE)
    for i, y in enumerate((476, 502, 528, 554)):
        line(d, [(128, y), (396 - i * 26, y)], MUTE, 5)
    # red seal: circle + slash over a coin
    ellipse(d, (330, 556, 396, 622), outline=BRICK, width=6)
    line(d, [(338, 614), (388, 564)], BRICK, 6)
    text(d, (363, 589), "$", f(BOLD, 34), BRICK, anchor="mm")

    # two named silhouettes
    silhouette(d, 162, 660, 150, 130, NAVY2)
    silhouette(d, 362, 660, 150, 130, NAVY2)
    text(d, (162, 806), "Zohair", f(BOLD, 40), INK, anchor="ma")
    text(d, (162, 852), "Hassib", f(BOLD, 40), INK, anchor="ma")
    text(d, (362, 806), "Kazem", f(BOLD, 40), INK, anchor="ma")
    text(d, (362, 852), "Hamad", f(BOLD, 40), INK, anchor="ma")

    # footer: why the date matters (attacks were 2024; the sanctions are today)
    text(d, (262, 936), "Linked to 2024 antisemitic arson",
         f(ITAL, 30), BRICK_D, anchor="ma")

    # ---- right column: three stacked panels ----
    # -- panel 2: New Zealand election --
    rrect(d, (520, 168, 1008, 436), 10, fill=NAVY2)
    badge(d, 556, 208, 27, 2, GOLD, NAVY)
    kicker(d, 596, 188, "NEW ZEALAND", GOLD, 30)
    head = fit(d, "OFFICIAL ELECTION RESULTS", BOLD, 36, 452)
    text(d, (544, 232), "OFFICIAL ELECTION RESULTS", head, IVORY, anchor="la")
    # parliament seats pictogram: filled seats, majority line, one empty seat
    seat_y, seat_w, seat_h, gap = 300, 24, 30, 8
    x = 544
    for _ in range(11):
        rrect(d, (x, seat_y, x + seat_w, seat_y + seat_h), 5, fill=IVORY)
        x += seat_w + gap
    line(d, [(x + 4, seat_y - 14), (x + 4, seat_y + seat_h + 14)], GOLD, 5)
    x += 16
    rrect(d, (x, seat_y, x + seat_w, seat_y + seat_h), 5,
          outline=GOLD, width=4)
    text(d, (x + seat_w / 2, seat_y + seat_h + 30), "1 SHORT",
         f(BOLD, 20), GOLD, anchor="ma")
    text(d, (544, 384), "Luxon coalition: 1 seat short",
         f(BOLD, 30), IVORY, anchor="la")

    # -- panel 3: Hong Kong ferry --
    rrect(d, (520, 448, 1008, 722), 10, fill=IVORY)
    badge(d, 556, 488, 27, 3, CYAN_D, IVORY)
    kicker(d, 596, 468, "HONG KONG", CYAN_D, 30)
    head3 = fit(d, "Ferry hits pier facilities", BOLD, 36, 452)
    text(d, (544, 512), "Ferry hits pier facilities", head3, INK, anchor="la")
    # ferry bow touching a damaged pier, over water
    d.polygon([(544 * SS, 640 * SS), (660 * SS, 640 * SS),
               (640 * SS, 668 * SS), (560 * SS, 668 * SS)], fill=CYAN_D)
    rect(d, (560, 606, 640, 640), fill=NAVY2)
    for wx in (570, 592, 614):
        rect(d, (wx, 616, wx + 12, 632), fill=IVORY)
    # pier posts + deck
    for px in (676, 700, 724):
        rect(d, (px, 600, px + 10, 668), fill=(122, 96, 70))
    rect(d, (668, 592, 742, 604), fill=(122, 96, 70))
    # impact star at the contact point
    cx, cy = 668, 622
    for ang in range(0, 360, 45):
        import math
        a = math.radians(ang)
        line(d, [(cx, cy), (cx + 16 * math.cos(a), cy + 16 * math.sin(a))],
             GOLD_D, 4)
    # water lines
    for wy in (684, 700):
        line(d, [(544, wy), (760, wy)], CYAN, 4)
    text(d, (790, 612), "25+", f(BOLD, 58), BRICK, anchor="la")
    text(d, (790, 668), "injured", f(BOLD, 30), INK, anchor="la")

    # -- panel 4: AFP cyberattack --
    rrect(d, (520, 734, 1008, 1008), 10, fill=NAVY2)
    badge(d, 556, 774, 27, 4, CYAN, NAVY)
    kicker(d, 596, 754, "AFP", CYAN, 30)
    head4 = fit(d, "Cyberattack", BOLD, 52, 240)
    text(d, (544, 800), "Cyberattack", head4, IVORY, anchor="la")
    sub4 = fit(d, "Client platform", BOLD, 30, 240)
    text(d, (544, 868), "Client platform", sub4, IVORY, anchor="la")
    text(d, (544, 906), "shut down", f(BOLD, 30), GOLD, anchor="la")
    # dark screen with AFP + padlock
    rrect(d, (800, 790, 972, 946), 8, fill=NAVY3, outline=CYAN, width=3)
    text(d, (886, 812), "AFP", f(BOLD, 40), CYAN, anchor="ma")
    ellipse(d, (858, 872, 914, 928), fill=CYAN)
    d.arc([int(866 * SS), int(856 * SS), int(906 * SS), int(892 * SS)],
          start=180, end=360, fill=CYAN, width=int(7 * SS))
    text(d, (886, 900), "!", f(BOLD, 30), NAVY, anchor="mm")
    rect(d, (868, 952, 904, 962), fill=CYAN)

    return img.resize((W, H), Image.LANCZOS)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    img = draw_image()
    path = os.path.join(out_dir, "entry.png")
    img.save(path, format="PNG", optimize=True)
    print(f"wrote {path} ({img.size[0]}x{img.size[1]})")


if __name__ == "__main__":
    main()
