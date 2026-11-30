#!/usr/bin/env python3
"""Draw entry.png: 29 November 2026 world news in one image.

Newspaper front-page layout, 1024x1024, code-drawn with Pillow only
(DejaVu Sans). Deterministic: no timestamps, no randomness, no network.
Stories verified from real reporting on 29 November 2026:
 1. Spain snap election — PP 134 seats, Vox 52; Sanchez concedes (Al Jazeera, Reuters, CNN, WSJ)
 2. Pakistan sends troops to Saudi Arabia under the Mecca pact (AP, Al Jazeera, Straits Times)
 3. El Nino floods in Ecuador and Peru — 34 dead, 47,000 affected in Ecuador (Al Jazeera, SCMP)
 4. Uganda starts Africa's first mRNA Ebola vaccine trial, 224 volunteers (Al Jazeera, Algenom)
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (26, 26, 26)
NAVY = (20, 38, 63)
RED = (192, 57, 43)
GREY = (110, 110, 105)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
F_BOLD = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
F_REG = os.path.join(FONT_DIR, "DejaVuSans.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Word-wrap text to max_w; returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_ballot(d, x0, y0, x1, y1, accent):
    """Ballot box with a slip and a check mark."""
    cx = (x0 + x1) // 2
    # slip above the box, tilted
    slip = [(cx - 34, y0 + 22), (cx + 34, y0 + 10), (cx + 40, y0 + 48), (cx - 28, y0 + 60)]
    d.polygon(slip, fill=(255, 255, 255), outline=INK, width=2)
    d.line([(cx - 22, y0 + 36), (cx + 22, y0 + 28)], fill=GREY, width=2)
    # box: a proper box, not a bar
    d.rectangle([cx - 84, y0 + 58, cx + 84, y1 - 10], fill=NAVY, outline=INK, width=2)
    d.rectangle([cx - 30, y0 + 58, cx + 30, y0 + 66], fill=(255, 255, 255))
    # check mark on the box face
    d.line([(cx - 56, y1 - 40), (cx - 34, y1 - 20), (cx + 8, y1 - 62)],
           fill=accent, width=7, joint="curve")


def draw_helmets(d, x0, y0, x1, y1, accent):
    """Three helmets in a row."""
    centers = [(x0 + 90, y1 - 34), (x0 + 224, y1 - 34), (x0 + 358, y1 - 34)]
    for i, (cx, cy) in enumerate(centers):
        col = accent if i == 1 else (139, 115, 66)
        d.pieslice([cx - 52, cy - 52, cx + 52, cy + 52], 180, 360, fill=col, outline=INK, width=2)
        d.rectangle([cx - 62, cy - 4, cx + 62, cy + 6], fill=col, outline=INK, width=2)
        if i == 1:
            d.ellipse([cx - 10, cy - 42, cx + 10, cy - 22], fill=(255, 255, 255))


def draw_flood(d, x0, y0, x1, y1, accent):
    """A house half under water, with waves and rain."""
    # rain
    for i, rx in enumerate(range(x0 + 30, x1 - 20, 46)):
        d.line([(rx, y0 + 8), (rx - 8, y0 + 30)], fill=GREY, width=3)
    # house: roof apex y0+30, eaves y0+64, body y0+64..y0+96
    hx0, hx1 = x0 + 170, x0 + 278
    d.rectangle([hx0, y0 + 64, hx1, y0 + 96], fill=(233, 220, 196), outline=INK, width=2)
    d.polygon([(hx0 - 12, y0 + 64), ((hx0 + hx1) // 2, y0 + 30), (hx1 + 12, y0 + 64)],
              fill=accent, outline=INK, width=2)
    d.rectangle([(hx0 + hx1) // 2 - 14, y0 + 74, (hx0 + hx1) // 2 + 14, y0 + 96],
                fill=NAVY, outline=INK, width=2)
    # water band over the lower half (starts a little lower so the wall shows)
    d.rectangle([x0 + 8, y0 + 66, x1 - 8, y1 - 8], fill=accent)
    for wy in (y0 + 76, y0 + 90, y0 + 104):
        pts = []
        for px in range(x0 + 8, x1 - 8, 8):
            pts.append((px, wy + int(5 * math.sin((px - x0) / 26.0))))
        d.line(pts, fill=(255, 255, 255), width=3)


def draw_syringe(d, x0, y0, x1, y1, accent):
    """A syringe at 45 degrees next to a vial."""
    # vial
    vx0, vy0, vx1, vy1 = x0 + 40, y0 + 46, x0 + 96, y1 - 18
    d.rectangle([vx0, vy0, vx1, vy1], fill=(255, 255, 255), outline=INK, width=2)
    d.rectangle([vx0 + 12, vy0 - 14, vx1 - 12, vy0], fill=accent, outline=INK, width=2)
    d.rectangle([vx0 + 4, vy1 - 34, vx1 - 4, vy1 - 4], fill=accent)
    # syringe barrel (diagonal), kept inside the band
    bx, by = x0 + 150, y0 + 100
    ex, ey = x0 + 290, y0 + 30
    d.line([(bx, by), (ex, ey)], fill=INK, width=26)
    d.line([(bx + 8, by - 8), (ex - 8, ey + 8)], fill=accent, width=16)
    d.line([(ex, ey), (ex + 34, ey - 20)], fill=INK, width=4)
    d.line([(bx, by), (bx - 24, by + 18)], fill=INK, width=8)
    d.line([(bx - 30, by + 12), (bx - 18, by + 24)], fill=INK, width=8)


PANELS = [
    {
        "kicker": "EUROPE  ·  ELECTION",
        "color": (192, 57, 43),
        "tint": (244, 226, 222),
        "headline": "SPAIN VOTES RIGHT",
        "facts": ["People's Party wins 134 seats; Vox 52",
                  "Sánchez concedes after eight years"],
        "pic": draw_ballot,
    },
    {
        "kicker": "MIDDLE EAST  ·  DEFENCE",
        "color": (183, 121, 31),
        "tint": (246, 236, 214),
        "headline": "TROOPS TO SAUDI ARABIA",
        "facts": ["Pakistan deploys troops under Mecca pact",
                  "Houthi attacks on the kingdom escalate"],
        "pic": draw_helmets,
    },
    {
        "kicker": "LATIN AMERICA  ·  CLIMATE",
        "color": (36, 113, 163),
        "tint": (222, 235, 244),
        "headline": "FLOODS SWAMP ECUADOR AND PERU",
        "facts": ["34 dead, 47,000 affected in Ecuador",
                  "Waist-high water floods Piura, Peru"],
        "pic": draw_flood,
    },
    {
        "kicker": "AFRICA  ·  HEALTH",
        "color": (30, 132, 73),
        "tint": (222, 240, 229),
        "headline": "AFRICA'S FIRST mRNA EBOLA VACCINE TRIAL",
        "facts": ["Uganda begins trial in 224 volunteers",
                  "Bundibugyo strain, DRC cases 12,000+"],
        "pic": draw_syringe,
    },
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    d.rectangle([0, 0, W, 150], fill=NAVY)
    f_small = font(F_BOLD, 24)
    f_date = font(F_BOLD, 66)
    f_sub = font(F_REG, 23)
    d.text((W // 2, 26), "THE WORLD IN ONE IMAGE", font=f_small, fill=(255, 255, 255),
           anchor="ma")
    d.text((W // 2, 56), "29 NOVEMBER 2026", font=f_date, fill=(255, 255, 255), anchor="ma")
    d.text((W // 2, 126), "SUNDAY  ·  FOUR STORIES FROM AROUND THE WORLD", font=f_sub,
           fill=(200, 208, 220), anchor="ma")
    d.rectangle([0, 150, W, 158], fill=RED)

    # ---- 2x2 story grid ----
    gx, gy = 24, 174
    pw, ph, gut = 480, 378, 16
    f_kick = font(F_BOLD, 20)
    f_head = font(F_BOLD, 30)
    f_fact = font(F_REG, 21)
    for i, p in enumerate(PANELS):
        px = gx + (i % 2) * (pw + gut)
        py = gy + (i // 2) * (ph + gut)
        d.rectangle([px, py, px + pw, py + ph], fill=(255, 255, 255),
                    outline=(180, 175, 165), width=2)
        d.rectangle([px, py, px + pw, py + 8], fill=p["color"])
        d.text((px + 18, py + 20), p["kicker"], font=f_kick, fill=p["color"])
        # pictogram on a tinted band
        d.rectangle([px + 16, py + 52, px + pw - 16, py + 172], fill=p["tint"])
        p["pic"](d, px + 16, py + 52, px + pw - 16, py + 172, p["color"])
        # headline, up to 2 lines
        lines = wrap(d, p["headline"], f_head, pw - 36)[:2]
        hy = py + 188
        for ln in lines:
            d.text((px + 18, hy), ln, font=f_head, fill=INK)
            hy += 36
        # facts, one line each
        fy = py + 272
        for fact in p["facts"]:
            f = f_fact
            if d.textlength(fact, font=f) > pw - 36:
                f = font(F_REG, 19)
            d.text((px + 18, fy), fact, font=f, fill=(60, 60, 60))
            fy += 30

    # ---- footer ----
    d.rectangle([0, 962, W, H], fill=NAVY)
    f_foot = font(F_REG, 21)
    d.text((W // 2, 972), "Sources: Al Jazeera · Reuters · AP · CNN  —  reported 29 November 2026",
           font=f_foot, fill=(200, 208, 220), anchor="ma")

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG")
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
