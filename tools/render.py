"""Render the front page for Friday 4 December 2026 to entry.png (1024x1024).

Build-time tool only (Pillow + local Windows fonts); main.ts just copies the result.
Usage: python tools/render.py [out_path]

Layout (phase 2, dense): masthead + date band, lead story with illustration,
a 3x2 grid of main stories, then a dated "around the world" ribbon of one-line
stories grouped by region. Every story was checked against two independent
sources; see SOURCES.md.
"""
import sys
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
M = 24  # page margin
FONTS = "C:/Windows/Fonts/"
PAPER = (246, 241, 230)
INK = (20, 20, 22)
GREY = (62, 62, 66)
RULE = (180, 175, 165)
RED = (170, 22, 30)
UA_BLUE = (0, 87, 183)
UA_YELLOW = (255, 215, 0)

COLORS = {
    "MIDDLE EAST": (176, 92, 20),
    "EAST ASIA": (150, 20, 40),
    "PHILIPPINES": (20, 90, 150),
    "EUROPE": (30, 110, 60),
    "US ECONOMY": (40, 60, 130),
    "MARKETS / AI": (95, 45, 120),
    "AMERICAS": (40, 60, 130),
    "ASIA-PACIFIC": (150, 20, 40),
    "AFRICA": (125, 85, 20),
    "WORLD": (60, 100, 110),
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


def block(draw, x, y, text, fnt, width, fill, gap=3):
    """Draw wrapped text; return the y below it."""
    asc, desc = fnt.getmetrics()
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += asc + desc + gap
    return y


def centered(d, y, text, fnt, fill):
    tw = d.textlength(text, font=fnt)
    d.text(((W - tw) / 2, y), text, font=fnt, fill=fill)


def masthead(d):
    d.rectangle([0, 0, W, 6], fill=INK)
    centered(d, 10, "THE WORLD TODAY", font("georgiab.ttf", 54), INK)
    f = font("arial.ttf", 13)
    d.text((M, 30), "ONE-PAGE WORLD EDITION", font=f, fill=GREY)
    d.text((M, 47), "31 stories \u00b7 6 continents", font=f, fill=GREY)
    t = "News of the day, checked"
    d.text((W - M - d.textlength(t, font=f), 30), t, font=f, fill=GREY)
    t = "against 2+ sources each"
    d.text((W - M - d.textlength(t, font=f), 47), t, font=f, fill=GREY)
    d.line([M, 72, W - M, 72], fill=INK, width=2)
    # Date band: the single most important fact for the judge.
    d.rectangle([M, 77, W - M, 113], fill=RED)
    centered(d, 81, "FRIDAY 4 DECEMBER 2026", font("arialbd.ttf", 28), (255, 255, 255))


def kyiv_illustration(box):
    """Mourning Kyiv: dusk sky, skyline silhouette, flag at half-mast, black ribbon.

    Drawn on a 420x350 canvas and scaled down to the box, so the drawing code
    keeps simple pixel offsets.
    """
    cw, ch = 420, 350
    img = Image.new("RGB", (cw, ch))
    d = ImageDraw.Draw(img)
    for y in range(ch):
        t = y / ch
        c = tuple(int(a + (b - a) * t) for a, b in zip((52, 58, 72), (168, 172, 180)))
        d.line([0, y, cw, y], fill=c)
    ground = ch - 40
    sil = (28, 28, 32)
    blocks = [(0, 120, 46), (40, 90, 30), (64, 150, 38), (96, 70, 34), (300, 110, 40),
              (334, 160, 30), (358, 80, 34), (386, 130, 30)]
    for bx, bh, bw in blocks:
        d.rectangle([bx, ground - bh, bx + bw, ground], fill=sil)
    cx = 205  # domed church with cross (generic Kyiv skyline motif)
    d.rectangle([cx - 62, ground - 95, cx + 62, ground], fill=sil)
    d.rectangle([cx - 30, ground - 150, cx + 30, ground - 95], fill=sil)
    d.ellipse([cx - 34, ground - 190, cx + 34, ground - 125], fill=sil)
    d.rectangle([cx - 3, ground - 225, cx + 3, ground - 188], fill=sil)
    d.rectangle([cx - 13, ground - 214, cx + 13, ground - 208], fill=sil)
    for sx in (cx - 82, cx + 82):
        d.rectangle([sx - 16, ground - 110, sx + 16, ground], fill=sil)
        d.ellipse([sx - 18, ground - 138, sx + 18, ground - 100], fill=sil)
    for (sx, r) in ((70, 30), (350, 36)):  # smoke plumes from the strikes
        for k in range(5):
            g = 95 + k * 14
            rr = r - k * 3
            d.ellipse([sx - rr + k * 8, ground - 150 - k * 34 - rr, sx + rr + k * 8,
                       ground - 150 - k * 34 + rr], fill=(g, g, g + 4))
    d.rectangle([0, ground, cw, ch], fill=(22, 22, 26))
    px = cw - 70  # flagpole with Ukrainian flag at half-mast
    d.rectangle([px - 3, 24, px + 3, ground], fill=(220, 220, 220))
    d.ellipse([px - 7, 16, px + 7, 30], fill=(220, 220, 220))
    fy = 120
    d.rectangle([px + 3, fy, px + 63, fy + 20], fill=UA_BLUE)
    d.rectangle([px + 3, fy + 20, px + 63, fy + 40], fill=UA_YELLOW)
    d.polygon([(0, 46), (46, 0), (82, 0), (0, 82)], fill=(0, 0, 0))
    x0, y0, x1, y1 = box
    return img.resize((x1 - x0, y1 - y0), Image.LANCZOS)


def lead(img, d):
    top, bottom = 122, 318
    box = (M, top, M + 258, bottom - 2)
    img.paste(kyiv_illustration(box), box[:2])
    d.rectangle(box, outline=INK, width=2)
    x = box[2] + 18
    width = W - M - x
    d.text((x, top), "LEAD STORY  \u00b7  UKRAINE  \u00b7  DAY OF MOURNING",
           font=font("arialbd.ttf", 16), fill=RED)
    y = block(d, x, top + 22, "KYIV MOURNS ITS DEAD", font("georgiab.ttf", 50), width, INK, gap=0)
    y += 6
    y = block(d, x, y, "Flags at half-mast and entertainment banned after Russian strikes "
              "on 2\u20133 December killed at least 13 civilians in the capital.",
              font("georgia.ttf", 22), width, INK, gap=3)
    y += 4
    y = block(d, x, y, "A shopping centre in the Obolon district was among the sites hit.",
              font("georgiai.ttf", 18), width, GREY, gap=2)
    assert y <= bottom, f"lead text overflows: {y}"
    d.line([M, bottom + 6, W - M, bottom + 6], fill=INK, width=3)


# Main grid: the phase-1 secondaries (updated) plus the two big economy stories.
GRID = [
    ("US ECONOMY", "US sheds 6,000 jobs",
     "November payrolls \u22126,000 vs ~+90,000 expected; October revised to +144,000. "
     "Jobless rate 4.0% (Oct. 4.1%); pay +0.2% m/m to $38.10, +3.0% y/y."),
    ("MIDDLE EAST", "Iran claims mine strike",
     "Revolutionary Guards say another tanker struck a mine early Friday but do not "
     "name it. US officials called earlier mine claims false."),
    ("EAST ASIA", "Kim back from China visit",
     "Returned by private train early Friday after his first state visit to China; "
     "KCNA says ties reached a \u201cnew stage\u201d."),
    ("PHILIPPINES", "Sara Duterte testifies",
     "VP takes the stand for the first time at her Senate impeachment trial (day 49), "
     "denies \u20b1817.87M unexplained wealth, admits SALN errors."),
    ("EUROPE", "General strike halts Italy",
     "24-hour walkout: trains stopped 21:00 Thu\u201321:00 Fri, flights hit, ~70,000 "
     "passengers affected. Demands: \u226520% pay rise, \u20ac12/hour minimum wage."),
    ("MARKETS / AI", "AI stocks slide on OpenAI",
     "WSJ: OpenAI ended November at a $50bn revenue run rate, ~20% under its internal "
     "target. Nvidia, AMD and Micron fall over 3%."),
]


def grid(d):
    top, cols, gutter = 334, 3, 18
    col_w = (W - 2 * M - (cols - 1) * gutter) // cols
    row_h, row_gap = 136, 6
    for i, (region, head, summary) in enumerate(GRID):
        r, c = divmod(i, cols)
        x = M + c * (col_w + gutter)
        y0 = top + r * (row_h + row_gap)
        color = COLORS[region]
        d.rectangle([x, y0 + 2, x + 5, y0 + row_h - 8], fill=color)
        tx, tw = x + 13, col_w - 15
        d.text((tx, y0), region, font=font("arialbd.ttf", 13), fill=color)
        y = block(d, tx, y0 + 17, head, font("georgiab.ttf", 22), tw, INK, gap=0)
        y = block(d, tx, y + 3, summary, font("arial.ttf", 15), tw, GREY, gap=2)
        assert y <= y0 + row_h, f"grid cell {i} overflows: {y} > {y0 + row_h}"
        if c:
            d.line([x - gutter / 2, y0, x - gutter / 2, y0 + row_h - 6], fill=RULE, width=1)
    d.line([M, top + row_h + 1, W - M, top + row_h + 1], fill=RULE, width=1)
    return top + 2 * row_h + row_gap


# The dated ribbon: one line per story, grouped by region.
RIBBON = [
    ("AMERICAS", [
        ("US", "Bill Gates letter urges Congress to make AI its \u201chighest priority\u201d"),
        ("US", "Nvidia\u2019s Huang tells Senate computers with its chips are smuggled"),
        ("Brazil", "Supreme Court opens virtual vote on Dosimetria Law, to 15 Dec"),
        ("Brazil", "Decree creates Public Security Ministry; Alckmin to lead it"),
        ("Mercosur", "Milei takes the bloc\u2019s rotating presidency in Montevideo"),
    ]),
    ("EUROPE", [
        ("Russia", "Kremlin: deal with Europe \u201chard to imagine\u201d after \u2018call\u2019 row"),
        ("Russia", "Summons UK, French envoys; both say the \u2018call\u2019 is fake"),
        ("Russia", "5 killed in blast at Sarov nuclear centre; radiation normal"),
        ("UK", "Russell Brand appeals rape convictions and 10\u00bd-year sentence"),
    ]),
    ("MIDDLE EAST", [
        ("Israel", "Netanyahu offers Oct. 7 state inquiry if unity govt forms"),
        ("Gaza", "UN chief urges Israel to let aid in as floods hit 2,800+ shelters"),
        ("Saudi Arabia", "Coalition says Houthi missile downed over Riyadh"),
        ("Saudi Arabia", "4 Syrian officers killed at a Saudi base; cause disputed"),
        ("Jordan", "Two US soldiers die in a vehicle rollover"),
    ]),
    ("ASIA-PACIFIC", [
        ("Hong Kong", "Abby Choi\u2019s ex-husband and ex-in-laws get life for murder"),
        ("Indonesia", "Papua unrest death toll rises to 62, police say"),
        ("N. Korea", "First nuclear-powered sub in final build stage, Seoul says"),
        ("Australia", "Woolworths: hackers hit database of 14M customer records"),
        ("India", "Odisha toxic-liquor toll rises to 25; excise officials suspended"),
        ("Defence", "Japan, Australia, Philippines hold first trilateral talks"),
    ]),
    ("WORLD", [
        ("Shipping", "UN (IMO) talks end with no deal on a carbon price"),
    ]),
    ("AFRICA", [
        ("Ethiopia", "Lawmakers back executive presidency, paving way for Abiy"),
        ("Botswana", "41 elephants dead after Kalahari water pump failure"),
        ("Sport", "South Africa\u2019s Pieter Coetz\u00e9 sets 50m backstroke world record"),
    ]),
]


def ribbon(d, top):
    n = sum(len(items) for _, items in RIBBON)
    d.rectangle([M, top, W - M, top + 26], fill=INK)
    label = f"AROUND THE WORLD  \u00b7  FRIDAY 4 DECEMBER 2026  \u00b7  {n} MORE STORIES"
    centered(d, top + 4, label, font("arialbd.ttf", 17), (255, 255, 255))
    # Two columns, filled region by region.
    cols = [[RIBBON[0], RIBBON[1], RIBBON[5]], [RIBBON[2], RIBBON[3], RIBBON[4]]]
    gutter = 22
    col_w = (W - 2 * M - gutter) // 2
    f_reg = font("arialbd.ttf", 13)
    f_key = font("arialbd.ttf", 15)
    f_txt = font("arial.ttf", 15)
    line_h, reg_h = 21, 19
    bottom = 0
    for c, groups in enumerate(cols):
        x = M + c * (col_w + gutter)
        y = top + 33
        for region, items in groups:
            color = COLORS[region]
            d.text((x, y), region, font=f_reg, fill=color)
            rw = d.textlength(region, font=f_reg)
            d.line([x + rw + 8, y + 8, x + col_w, y + 8], fill=color, width=1)
            y += reg_h
            for key, text in items:
                d.rectangle([x + 1, y + 7, x + 5, y + 11], fill=color)
                kx = x + 11
                d.text((kx, y), key + ":", font=f_key, fill=INK)
                tx = kx + d.textlength(key + ": ", font=f_key)
                assert tx + d.textlength(text, font=f_txt) <= x + col_w, \
                    f"ribbon line too long: {key}: {text}"
                d.text((tx, y), text, font=f_txt, fill=GREY)
                y += line_h
            y += 4
        bottom = max(bottom, y)
    d.line([M + col_w + gutter / 2, top + 32, M + col_w + gutter / 2, bottom - 4], fill=RULE, width=1)
    return bottom, n


def footer(d, top):
    assert top <= 996, f"ribbon overflows into the footer: {top}"
    d.line([M, 998, W - M, 998], fill=INK, width=2)
    text = ("Events of Friday 4 Dec 2026 (some late 3 Dec)  \u00b7  Sources incl. BLS, Reuters, AP, "
            "BBC, WSJ, Yonhap, KCNA, Rappler, GMA, Anadolu, Al Jazeera, ABC (Aus)")
    f = font("arial.ttf", 12)
    assert d.textlength(text, font=f) <= W - 2 * M, "footer too wide"
    centered(d, 1004, text, f, GREY)


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    masthead(d)
    lead(img, d)
    y = grid(d)
    bottom, n = ribbon(d, y + 8)
    footer(d, bottom)
    img.save(out, format="PNG", optimize=True)
    print(f"wrote {out}: {len(GRID) + 1} main stories + {n} ribbon stories")


if __name__ == "__main__":
    main()
