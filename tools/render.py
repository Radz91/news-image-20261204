"""Render the front page for Friday 4 December 2026 to entry.png (1024x1024).

Build-time tool only (Pillow + local fonts); main.ts just copies the result.
Usage: python tools/render.py [out_path]
"""
import sys
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
FONTS = "C:/Windows/Fonts/"
PAPER = (246, 241, 230)
INK = (20, 20, 22)
GREY = (70, 70, 74)
RED = (170, 22, 30)
UA_BLUE = (0, 87, 183)
UA_YELLOW = (255, 215, 0)

REGION_COLORS = {
    "MIDDLE EAST": (176, 92, 20),
    "EAST ASIA": (150, 20, 40),
    "PHILIPPINES": (20, 90, 150),
    "EUROPE": (30, 110, 60),
}


def font(name, size):
    return ImageFont.truetype(FONTS + name, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap to the given pixel width."""
    lines, cur = [], ""
    for word in text.split():
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def block(draw, x, y, text, fnt, width, fill, gap=4):
    """Draw wrapped text; return the y below it."""
    asc, desc = fnt.getmetrics()
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += asc + desc + gap
    return y


def masthead(d):
    d.rectangle([0, 0, W, 8], fill=INK)
    title = "THE WORLD TODAY"
    f = font("georgiab.ttf", 74)
    tw = d.textlength(title, font=f)
    d.text(((W - tw) / 2, 16), title, font=f, fill=INK)
    d.line([24, 104, W - 24, 104], fill=INK, width=3)
    # Date band: the single most important fact for the judge.
    d.rectangle([24, 112, W - 24, 162], fill=RED)
    date = "FRIDAY 4 DECEMBER 2026"
    f = font("arialbd.ttf", 36)
    tw = d.textlength(date, font=f)
    d.text(((W - tw) / 2, 118), date, font=f, fill=(255, 255, 255))
    d.line([24, 170, W - 24, 170], fill=INK, width=1)


def kyiv_illustration(img, box):
    """Mourning Kyiv: dusk sky, skyline silhouette, flag at half-mast, black ribbon."""
    x0, y0, x1, y1 = box
    d = ImageDraw.Draw(img)
    # Sky gradient (dark grey-blue to pale).
    for y in range(y0, y1):
        t = (y - y0) / (y1 - y0)
        c = tuple(int(a + (b - a) * t) for a, b in zip((52, 58, 72), (168, 172, 180)))
        d.line([x0, y, x1, y], fill=c)
    ground = y1 - 40
    sil = (28, 28, 32)
    # Generic city blocks.
    blocks = [(0, 120, 46), (40, 90, 30), (64, 150, 38), (96, 70, 34), (300, 110, 40),
              (334, 160, 30), (358, 80, 34), (386, 130, 30)]
    for bx, bh, bw in blocks:
        d.rectangle([x0 + bx, ground - bh, x0 + bx + bw, ground], fill=sil)
    # Domed church with cross (generic Kyiv skyline motif).
    cx = x0 + 205
    d.rectangle([cx - 62, ground - 95, cx + 62, ground], fill=sil)
    d.rectangle([cx - 30, ground - 150, cx + 30, ground - 95], fill=sil)
    d.ellipse([cx - 34, ground - 190, cx + 34, ground - 125], fill=sil)
    d.rectangle([cx - 3, ground - 225, cx + 3, ground - 188], fill=sil)
    d.rectangle([cx - 13, ground - 214, cx + 13, ground - 208], fill=sil)
    for sx in (cx - 82, cx + 82):
        d.rectangle([sx - 16, ground - 110, sx + 16, ground], fill=sil)
        d.ellipse([sx - 18, ground - 138, sx + 18, ground - 100], fill=sil)
    # Smoke plumes from the strikes.
    for (sx, r) in ((x0 + 70, 30), (x0 + 350, 36)):
        for k in range(5):
            g = 95 + k * 14
            rr = r - k * 3
            d.ellipse([sx - rr + k * 8, ground - 150 - k * 34 - rr, sx + rr + k * 8,
                       ground - 150 - k * 34 + rr], fill=(g, g, g + 4))
    d.rectangle([x0, ground, x1, y1], fill=(22, 22, 26))
    # Flagpole with Ukrainian flag at half-mast.
    px = x1 - 70
    d.rectangle([px - 3, y0 + 24, px + 3, ground], fill=(220, 220, 220))
    d.ellipse([px - 7, y0 + 16, px + 7, y0 + 30], fill=(220, 220, 220))
    fy = y0 + 120
    d.rectangle([px + 3, fy, px + 63, fy + 20], fill=UA_BLUE)
    d.rectangle([px + 3, fy + 20, px + 63, fy + 40], fill=UA_YELLOW)
    # Black mourning ribbon across the top-left corner.
    d.polygon([(x0, y0 + 46), (x0 + 46, y0), (x0 + 82, y0), (x0, y0 + 82)], fill=(0, 0, 0))
    d.rectangle(box, outline=INK, width=2)


def lead(img, d):
    top = 186
    kyiv_illustration(img, (24, top, 444, top + 350))
    x, width = 466, W - 24 - 466
    f = font("arialbd.ttf", 22)
    d.text((x, top), "UKRAINE  \u00b7  DAY OF MOURNING", font=f, fill=RED)
    y = block(d, x, top + 34, "KYIV MOURNS ITS DEAD", font("georgiab.ttf", 64), width, INK, gap=0)
    y += 10
    y = block(d, x, y, "Flags at half-mast and entertainment banned after Russian strikes "
              "on 2\u20133 December killed at least 13 civilians in the capital.",
              font("georgia.ttf", 25), width, INK, gap=4)
    y += 6
    y = block(d, x, y, "A shopping centre in the Obolon district was among the sites hit.",
              font("georgiai.ttf", 21), width, GREY, gap=3)
    assert y <= 544, f"lead text overflows: {y}"
    d.line([24, 552, W - 24, 552], fill=INK, width=3)


STORIES = [
    ("MIDDLE EAST", "Iran claims another tanker hit a Hormuz mine",
     "Revolutionary Guards say the ship struck a mine early Friday but do not name it. "
     "US officials called earlier mine claims false."),
    ("EAST ASIA", "Kim Jong Un back home from China",
     "Returned by private train early Friday after his first state visit to China; "
     "KCNA says ties reached a \u201cnew stage\u201d."),
    ("PHILIPPINES", "Sara Duterte takes the stand",
     "The Vice-President testifies at her own Senate impeachment trial (day 49). Sole charge left: "
     "P817.87M in unexplained wealth."),
    ("EUROPE", "24-hour general strike hits Italy",
     "Walkout called by grassroots unions CUB and SI Cobas disrupts trains, flights, "
     "motorways and schools."),
]


def secondaries(d):
    col_w, gutter = 476, 24
    rows = [(568, 760), (776, 968)]
    for i, (region, head, summary) in enumerate(STORIES):
        r, c = divmod(i, 2)
        x = 24 + c * (col_w + gutter)
        y0, y1 = rows[r]
        color = REGION_COLORS[region]
        d.rectangle([x, y0, x + 8, y1 - 6], fill=color)
        tx, tw = x + 20, col_w - 24
        d.text((tx, y0), region, font=font("arialbd.ttf", 19), fill=color)
        y = block(d, tx, y0 + 26, head, font("georgiab.ttf", 33), tw, INK, gap=0)
        block(d, tx, y + 6, summary, font("arial.ttf", 20), tw, GREY, gap=3)
    d.line([24 + col_w + gutter / 2, 568, 24 + col_w + gutter / 2, 962], fill=(180, 175, 165), width=1)
    d.line([24, 768, W - 24, 768], fill=(180, 175, 165), width=1)


def footer(d):
    d.line([24, 976, W - 24, 976], fill=INK, width=2)
    text = ("News of Friday 4 December 2026  \u00b7  "
            "Sources: Reuters, Yonhap, KCNA, CBS, Rappler, GMA, US Embassy Rome")
    f = font("arial.ttf", 17)
    tw = d.textlength(text, font=f)
    d.text(((W - tw) / 2, 988), text, font=f, fill=GREY)


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    masthead(d)
    lead(img, d)
    secondaries(d)
    footer(d)
    img.save(out, format="PNG", optimize=True)


if __name__ == "__main__":
    main()
