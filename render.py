#!/usr/bin/env python3
"""Friday 4 December 2026, one broadsheet page.

Drawn entirely with PIL and the DejaVu faces — no network, no fetched
pictures — so running it twice writes byte-identical PNG output.

Stories, each checked against reporting dated 4 December 2026
(Reuters, BBC, AP, WMO, UN, US Senate Banking Committee, wire roundups):
- Nvidia chief Jensen Huang is grilled in the Senate and concedes
  computers carrying Nvidia chips were smuggled into China.
- The World Meteorological Organization calls this the strongest
  El Nino on record, peaking by January and lasting into 2027.
- India's Parliament clears the women's reservation and
  delimitation bills; the upper house passes the seat-redrawing
  bill and adjourns sine die.
- Five number tiles and a twelve-story brief grid carry the rest.
"""

from PIL import Image as _Pic
from PIL import ImageDraw as _Pen
from PIL import ImageFont as _Type

SIDE = 1024
MARGIN = 28
INNER = SIDE - 2 * MARGIN

TINTS = {
    "paper": (247, 243, 235),
    "ink": (30, 28, 26),
    "muted": (110, 100, 88),
    "navy": (18, 42, 74),
    "crimson": (178, 28, 40),
    "teal": (14, 92, 88),
    "amber": (172, 110, 12),
    "sky": (40, 98, 158),
    "card": (255, 255, 255),
    "hair": (206, 198, 182),
    "gold": (198, 150, 28),
    "green": (34, 110, 60),
    "sand": (228, 214, 192),
    "slate": (90, 98, 110),
    "rose": (214, 178, 178),
}

_FACES = "/usr/share/fonts/truetype/dejavu/"


def _font(name, size):
    return _Type.truetype(_FACES + name, size)


FACES = {
    "title": _font("DejaVuSerif-Bold.ttf", 56),
    "dateline": _font("DejaVuSans.ttf", 20),
    "kicker": _font("DejaVuSans-Bold.ttf", 15),
    "lead_head": _font("DejaVuSans-Bold.ttf", 21),
    "lead_body": _font("DejaVuSans.ttf", 15),
    "tile_num": _font("DejaVuSans-Bold.ttf", 30),
    "tile_lbl": _font("DejaVuSans.ttf", 13),
    "section": _font("DejaVuSans-Bold.ttf", 17),
    "brief_head": _font("DejaVuSans-Bold.ttf", 16),
    "brief_body": _font("DejaVuSans.ttf", 14),
    "footer": _font("DejaVuSans.ttf", 13),
}


def wrap_lines(dc, text, face, width):
    """Greedy word wrap of text into lines fitting width pixels."""
    lines = []
    for piece in text.split("\n"):
        words = piece.split()
        cur = ""
        for word in words:
            trial = (cur + " " + word).strip()
            if dc.textlength(trial, font=face) <= width:
                cur = trial
                continue
            if cur:
                lines.append(cur)
            cur = word
        if cur:
            lines.append(cur)
    return lines


def draw_wrapped(dc, text, face, x, y, width, fill, spacing=4):
    """Draw wrapped text; returns the y just below the last line."""
    for line in wrap_lines(dc, text, face, width):
        dc.text((x, y), line, font=face, fill=fill)
        y += face.size + spacing
    return y


def draw_chip_scene(dc, x, y, w, h):
    """A smuggled AI chip: dark die, gold pins, a red-flagged route."""
    dc.rectangle([x, y, x + w, y + h], fill=TINTS["navy"])
    cx, cy = x + w // 2, y + h // 2
    dc.rectangle([cx - 52, cy - 40, cx + 52, cy + 40], fill=(8, 22, 44),
                 outline=TINTS["gold"], width=3)
    dc.rectangle([cx - 30, cy - 22, cx + 30, cy + 22], fill=TINTS["teal"])
    dc.text((cx - 12, cy - 12), "AI", font=FACES["kicker"],
            fill=TINTS["card"])
    for i in range(5):
        px = cx - 44 + i * 22
        dc.line([px, cy - 52, px, cy - 40], fill=TINTS["gold"], width=3)
        dc.line([px, cy + 40, px, cy + 52], fill=TINTS["gold"], width=3)
    for i in range(3):
        py = cy - 26 + i * 26
        dc.line([cx - 64, py, cx - 52, py], fill=TINTS["gold"], width=3)
        dc.line([cx + 52, py, cx + 64, py], fill=TINTS["gold"], width=3)
    dc.line([x + 14, y + h - 16, x + w - 14, y + h - 16],
            fill=TINTS["crimson"], width=4)
    dc.polygon([(x + w - 30, y + 12), (x + w - 14, y + 12),
                (x + w - 22, y + 26)], fill=TINTS["crimson"])


def draw_globe_scene(dc, x, y, w, h):
    """A warming globe: blue seas, green land, red heat rising."""
    dc.rectangle([x, y, x + w, y + h], fill=(216, 232, 240))
    cx, cy = x + w // 2, y + h // 2 + 10
    dc.ellipse([cx - 58, cy - 58, cx + 58, cy + 58], fill=TINTS["sky"],
               outline=TINTS["navy"], width=3)
    dc.ellipse([cx - 46, cy - 40, cx - 6, cy - 8], fill=TINTS["green"])
    dc.ellipse([cx + 2, cy + 6, cx + 44, cy + 42], fill=TINTS["green"])
    dc.ellipse([cx + 18, cy - 44, cx + 46, cy - 18], fill=TINTS["green"])
    for i, r in enumerate((58, 66, 74)):
        dc.arc([cx - r, cy - r, cx + r, cy + r], start=200, end=340,
               fill=TINTS["crimson"], width=4)
    for i in range(3):
        wy = y + h - 18 - i * 10
        dc.line([x + 16, wy, x + w - 16, wy], fill=TINTS["sky"], width=2)


def draw_parliament_scene(dc, x, y, w, h):
    """A parliament house: pediment, dome, columns, steps."""
    dc.rectangle([x, y, x + w, y + h], fill=TINTS["sand"])
    cx = x + w // 2
    dc.polygon([(cx - 78, y + 52), (cx + 78, y + 52), (cx, y + 14)],
               fill=TINTS["navy"])
    dc.arc([cx - 26, y + 18, cx + 26, y + 66], start=180, end=360,
           fill=TINTS["gold"], width=5)
    for i in range(5):
        colx = cx - 64 + i * 32
        dc.rectangle([colx - 6, y + 56, colx + 6, y + 116],
                     fill=TINTS["card"], outline=TINTS["navy"], width=2)
    dc.rectangle([x + 20, y + 116, x + w - 20, y + 122],
                 fill=TINTS["navy"])
    dc.rectangle([x + 12, y + 122, x + w - 12, y + 128],
                 fill=TINTS["navy"])
    dc.rectangle([x + w - 62, y + h - 44, x + w - 18, y + h - 12],
                 fill=TINTS["crimson"])


LEADS = [
    {
        "scene": draw_chip_scene,
        "kicker": "WASHINGTON — CHIPS",
        "accent": "crimson",
        "head": "Senators grill Nvidia's Huang on smuggled chips",
        "body": "The chief executive concedes under oath that computers "
                "carrying Nvidia chips reached China; Warren warns of "
                "prosecution.",
    },
    {
        "scene": draw_globe_scene,
        "kicker": "CLIMATE — RECORD HEAT",
        "accent": "teal",
        "head": "Strongest El Niño on record to peak by January",
        "body": "The world weather agency says Pacific seas will run a "
                "record 3.6°C above normal, near-certain to last into "
                "2027.",
    },
    {
        "scene": draw_parliament_scene,
        "kicker": "NEW DELHI — PARLIAMENT",
        "accent": "amber",
        "head": "India passes women's quota and redraw of seats",
        "body": "Parliament clears the women's reservation and "
                "delimitation bills; the upper house passes the "
                "seat-redrawing bill and adjourns sine die.",
    },
]

TILES = [
    ("3.6°C", "El Niño peak above normal — a record, says the WMO"),
    ("$2.8bn", "UN appeal to fight hunger in the Horn of Africa"),
    ("5,366", "Nepal flood dead as the toll jumps again"),
    ("5.5", "Quake magnitude in Turkey's Çorum province"),
    ("$1.84bn", "Investor losses as the Trump token falls to 1¢"),
]

BRIEFS = [
    ("GENEVA", "Gukesh draws game 7 of the world chess title match "
               "against Sindarov."),
    ("OSLO", "Norway's ruling party moves to axe the Nobel Peace "
            "Prize committee chief."),
    ("SEOUL", "Korea's EV plan: 2m cars a year by 2030, with tax "
             "credits and battery swaps."),
    ("BERLIN", "Electric cars outsell hybrids in Germany's market "
             "for the first time in November."),
    ("MATHS", "An AI-aided Riemann proof leaves the Clay Institute "
            "weighing a $1m prize for a machine."),
    ("LONDON", "New asylum rules could cost taxpayers £1bn, the "
             "Refugee Council warns."),
    ("KHARTOUM", "Sudan welcomes the UAE's exit from the Quad group "
                "on its war."),
    ("MOSCOW", "Russia summons the French and British envoys over a "
             "fake call transcript."),
    ("TEXAS", "Appeals court clears the way for the Fort Hood "
            "gunman's execution."),
    ("OTTAWA", "Canada reports an AI-assisted cyberattack on "
             "government networks."),
    ("MARKETS", "Bitcoin hits a two-year low as US shutdown talks "
              "drag on."),
    ("DHAKA", "Asian Development Bank approves $350m for schools in "
             "Bangladesh."),
]


def build():
    page = _Pic.new("RGB", (SIDE, SIDE), TINTS["paper"])
    dc = _Pen.Draw(page)

    # Masthead.
    dc.rectangle([0, 0, SIDE, 116], fill=TINTS["navy"])
    dc.text((MARGIN, 14), "THE WORLD IN ONE DAY", font=FACES["title"],
            fill=TINTS["card"])
    dc.text((MARGIN, 82), "FRIDAY, 4 DECEMBER 2026  ·  15 STORIES  ·  "
            "AROUND THE WORLD", font=FACES["dateline"],
            fill=TINTS["gold"])
    dc.rectangle([0, 116, SIDE, 121], fill=TINTS["gold"])

    # Three leads.
    col_w = 312
    gap = 14
    top = 136
    for i, lead in enumerate(LEADS):
        x = MARGIN + i * (col_w + gap)
        lead["scene"](dc, x, top, col_w, 136)
        y = top + 148
        dc.text((x, y), lead["kicker"], font=FACES["kicker"],
                fill=TINTS[lead["accent"]])
        y += 22
        y = draw_wrapped(dc, lead["head"], FACES["lead_head"], x, y,
                         col_w, TINTS["ink"], spacing=2)
        draw_wrapped(dc, lead["body"], FACES["lead_body"], x, y + 4,
                     col_w, TINTS["muted"], spacing=3)

    # Number tiles.
    tile_y = 448
    tile_w = 184
    tile_gap = 12
    for i, (num, label) in enumerate(TILES):
        x = MARGIN + i * (tile_w + tile_gap)
        dc.rectangle([x, tile_y, x + tile_w, tile_y + 92],
                     fill=TINTS["card"], outline=TINTS["hair"], width=1)
        dc.rectangle([x, tile_y, x + tile_w, tile_y + 4],
                     fill=TINTS["crimson"])
        dc.text((x + 10, tile_y + 12), num, font=FACES["tile_num"],
                fill=TINTS["navy"])
        draw_wrapped(dc, label, FACES["tile_lbl"], x + 10, tile_y + 50,
                     tile_w - 20, TINTS["muted"], spacing=1)

    # Brief grid.
    gy = 556
    dc.text((MARGIN, gy), "THE DAY IN BRIEF", font=FACES["section"],
            fill=TINTS["ink"])
    dc.line([MARGIN + 210, gy + 12, SIDE - MARGIN, gy + 12],
            fill=TINTS["hair"], width=2)
    cell_w, cell_h = 312, 92
    row_gap = 6
    for i, (place, body) in enumerate(BRIEFS):
        row, col = divmod(i, 3)
        x = MARGIN + col * (cell_w + gap)
        y = gy + 30 + row * (cell_h + row_gap)
        dc.rectangle([x, y, x + cell_w, y + cell_h],
                     fill=TINTS["card"], outline=TINTS["hair"], width=1)
        dc.text((x + 10, y + 8), place, font=FACES["brief_head"],
                fill=TINTS["crimson"])
        draw_wrapped(dc, body, FACES["brief_body"], x + 10, y + 30,
                     cell_w - 20, TINTS["ink"], spacing=2)

    # Footer.
    fy = 982
    dc.line([MARGIN, fy, SIDE - MARGIN, fy], fill=TINTS["hair"], width=2)
    dc.text((MARGIN, fy + 8),
            "Reporting dated Friday 4 December 2026 — Reuters · BBC · "
            "AP · WMO · UN · US Senate · AFP",
            font=FACES["footer"], fill=TINTS["muted"])

    page.save("entry.png", format="PNG", optimize=True)


if __name__ == "__main__":
    build()
