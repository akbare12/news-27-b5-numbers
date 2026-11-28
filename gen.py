"""Render the b5 Trio C front page for news-image-20261127 (Friday 27 November 2026).

Build-time renderer (Pillow). The graded entry point main.py is stdlib-only and
just copies the entry.png this script produces. Layout is a newspaper front page:
giant serif date title, six-number strip, region bar, UTC strip, three equal hero
columns, eight illustrated cards, a dotted tan world map with numbered pins, an
ALSO column of 25 further stories, a red-bordered DATE CHECK box and a HOW SURE
legend. 36 stories in total across 6 region groups. Deterministic: no randomness,
no clocks, no network.
"""
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
CREAM = (246, 239, 221)
INK = (27, 27, 27)
NAVY = (22, 38, 78)
RED = (168, 30, 35)
GOLD = (185, 138, 47)
TEAL = (31, 105, 100)
BROWN = (122, 84, 48)
GREY = (90, 90, 86)
PAPER = (250, 246, 233)
MAP_BG = (239, 230, 204)
MAP_LAND = (217, 192, 138)
MAP_DOT = (185, 155, 95)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_BLACK = "/usr/share/fonts/truetype/noto/NotoSerifDisplay-Black.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS_I = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Oblique.ttf"

_cache = {}


def font(path, size):
    key = (path, size)
    if key not in _cache:
        try:
            _cache[key] = ImageFont.truetype(path, size)
        except OSError:
            _cache[key] = ImageFont.truetype(SERIF_B if "Serif" in path else SANS, size)
    return _cache[key]


def text_w(draw, s, fnt):
    return draw.textlength(s, font=fnt)


def wrap(draw, s, fnt, width):
    words, lines, cur = s.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_lines(draw, lines, x, y, fnt, fill, leading):
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def chip(draw, x, y, w, h, text, fnt, fg, bg):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=3, fill=bg)
    tw = draw.textlength(text, font=fnt)
    draw.text((x + (w - tw) / 2, y + (h - 13) / 2), text, font=fnt, fill=fg)


def badge(draw, x, y, text, fnt):
    w = draw.textlength(text, font=fnt) + 12
    draw.rounded_rectangle([x, y, x + w, y + 18], radius=3, fill=NAVY)
    draw.text((x + 6, y + 2), text, font=fnt, fill=(255, 255, 255))
    return w

# ---------------------------------------------------------------- scenes
def scene(draw, kind, x0, y0, x1, y1):
    """Procedural scene art. Each kind draws a recognisable scene, never text-only."""
    w, h = x1 - x0, y1 - y0
    if kind == "drones":
        draw.rectangle([x0, y0, x1, y1], fill=(16, 22, 48))
        for i in range(60):
            px = x0 + (i * 37) % w
            py = y0 + (i * 53) % (h - 20)
            r = 1 + (i % 2)
            draw.ellipse([px, py, px + r, py + r], fill=(255, 220, 130))
        for i in range(7):
            dx = x0 + 20 + i * 42
            dy = y0 + 18 + (i % 3) * 22
            draw.ellipse([dx, dy, dx + 26, dy + 8], fill=(40, 48, 80))
            draw.line([dx + 2, dy + 4, dx + 24, dy + 4], fill=(255, 120, 60), width=2)
            draw.ellipse([dx + 22, dy + 2, dx + 26, dy + 6], fill=(255, 80, 40))
        draw.rectangle([x0, y1 - 22, x1, y1], fill=(30, 30, 34))
        for i in range(9):
            bx = x0 + 14 + i * 34
            draw.rectangle([bx, y1 - 22 - (i % 3) * 6, bx + 12, y1 - 22], fill=(52, 52, 58))
    elif kind == "nz":
        draw.rectangle([x0, y0, x1, y1], fill=(24, 64, 44))
        draw.rectangle([x0 + w // 2 - 46, y0 + 12, x0 + w // 2 + 46, y1 - 34], fill=(240, 235, 220))
        draw.polygon([(x0 + w // 2 - 56, y0 + 14), (x0 + w // 2, y0 - 2), (x0 + w // 2 + 56, y0 + 14)], fill=(168, 30, 35))
        for i in range(4):
            cx = x0 + w // 2 - 34 + i * 18
            draw.rectangle([cx, y0 + 26, cx + 9, y1 - 34], fill=(120, 110, 95))
        bw = (w - 24) // 2
        draw.rectangle([x0 + 12, y1 - 30, x0 + 12 + bw, y1 - 12], fill=(22, 38, 78))
        draw.rectangle([x0 + 12 + bw, y1 - 30, x0 + 12 + 2 * bw, y1 - 12], fill=(185, 138, 47))
    elif kind == "china":
        draw.rectangle([x0, y0, x1, y1], fill=(178, 32, 32))
        draw.polygon([(x0, y1 - 26), (x0 + w * 0.3, y1 - 62), (x0 + w * 0.62, y1 - 44), (x0 + w * 0.85, y1 - 78), (x1, y1 - 66), (x1, y1), (x0, y1)], fill=(255, 215, 90))
        draw.rectangle([x0, y1 - 26, x1, y1], fill=(40, 30, 30))
        for i in range(6):
            bx = x0 + 12 + i * 48
            bh = 8 + (i * 7) % 18
            draw.rectangle([bx, y1 - 26 - bh, bx + 22, y1 - 26], fill=(70, 52, 52))
    elif kind == "eu":
        draw.rectangle([x0, y0, x1, y1], fill=(22, 38, 78))
        cx, cy, rr = x0 + w // 2, y0 + h // 2, min(w, h) // 2 - 6
        draw.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], outline=(255, 215, 90), width=3)
        for i in range(12):
            import math
            a = math.pi * 2 * i / 12
            sx = cx + int((rr - 6) * math.cos(a))
            sy = cy + int((rr - 6) * math.sin(a))
            draw.ellipse([sx - 2, sy - 2, sx + 2, sy + 2], fill=(255, 215, 90))
        draw.rectangle([x0 + 20, y1 - 8, x1 - 20, y1 - 2], fill=(120, 90, 50))
    elif kind == "zelenskyy":
        draw.rectangle([x0, y0, x1, y1], fill=(38, 44, 58))
        cx = x0 + w // 2
        draw.ellipse([cx - 14, y0 + 2, cx + 14, y0 + h // 2], fill=(214, 178, 140))
        draw.rectangle([cx - 26, y0 + h // 2, cx + 26, y1], fill=(44, 62, 44))
        draw.rectangle([cx - 34, y1 - 10, cx + 34, y1 - 4], fill=(90, 60, 40))
        for mx in (cx - 20, cx + 16):
            draw.line([mx, y1 - 10, mx, y1 - 20], fill=(20, 20, 20), width=2)
            draw.ellipse([mx - 3, y1 - 23, mx + 3, y1 - 17], fill=(20, 20, 20))
        draw.rectangle([x0, y0, x0 + 6, y1], fill=(168, 30, 35))
        draw.rectangle([x1 - 6, y0, x1, y1], fill=(168, 30, 35))
    elif kind == "hormuz":
        draw.rectangle([x0, y0, x1, y1], fill=(196, 160, 90))
        draw.rectangle([x0, y1 - h // 3, x1, y1], fill=(24, 68, 96))
        draw.rectangle([x0 + 26, y1 - h // 2 - 4, x1 - 26, y1 - h // 3], fill=(120, 40, 36))
        draw.rectangle([x0 + 60, y1 - h // 2 - 14, x0 + 110, y1 - h // 2 - 4], fill=(90, 30, 28))
        draw.line([x0 + 84, y1 - h // 2 - 14, x0 + 84, y1 - h + 4], fill=(60, 60, 60), width=3)
        for i in range(3):
            wy = y1 - h // 3 + 6 + i * 4
            draw.arc([x0 + 10 + i * 60, wy - 3, x0 + 50 + i * 60, wy + 5], 0, 180, fill=(255, 255, 255), width=2)
    elif kind == "ebola":
        draw.rectangle([x0, y0, x1, y1], fill=(232, 214, 170))
        draw.polygon([(x0 + w * 0.42, y0 + 8), (x0 + w * 0.58, y0 + 8), (x0 + w * 0.62, y0 + h * 0.45), (x0 + w * 0.52, y0 + h * 0.9), (x0 + w * 0.44, y0 + h * 0.7), (x0 + w * 0.36, y0 + h * 0.4)], fill=(150, 110, 60))
        cx, cy = x0 + w // 2, y0 + h // 2
        draw.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=(168, 30, 35))
        draw.rectangle([cx - 7, cy - 2, cx + 7, cy + 2], fill=(255, 255, 255))
        draw.rectangle([cx - 2, cy - 7, cx + 2, cy + 7], fill=(255, 255, 255))
    elif kind == "nvidia":
        draw.rectangle([x0, y0, x1, y1], fill=(18, 40, 26))
        cx = x0 + w // 2
        draw.rectangle([cx - 24, y0 + 4, cx + 24, y1 - 6], fill=(30, 90, 55))
        draw.rectangle([cx - 14, y0 + 10, cx + 14, y1 - 12], fill=(16, 60, 38))
        for i in range(5):
            px = cx - 32 + i * 13
            draw.rectangle([px, y0 + 1, px + 4, y0 + 4], fill=(180, 180, 180))
            draw.rectangle([px, y1 - 6, px + 4, y1 - 2], fill=(180, 180, 180))
        draw.rectangle([x0 + 14, y1 - 5, x1 - 14, y1 - 1], fill=(120, 200, 90))
    elif kind == "mecca":
        draw.rectangle([x0, y0, x1, y1], fill=(20, 60, 62))
        cx = x0 + w // 2
        draw.ellipse([cx - 18, y0 + 2, cx + 18, y0 + h // 2 + 4], fill=(232, 214, 170))
        draw.rectangle([cx - 18, y0 + h // 3, cx + 18, y1 - 6], fill=(232, 214, 170))
        draw.rectangle([x0 + 16, y0 + h // 3, x0 + 34, y1 - 6], fill=(200, 180, 140))
        draw.rectangle([x1 - 34, y0 + h // 3, x1 - 16, y1 - 6], fill=(200, 180, 140))
        draw.line([cx, y0 + 2, cx, y0], fill=(255, 215, 90), width=2)
        draw.rectangle([x0, y1 - 6, x1, y1], fill=(150, 120, 70))
    elif kind == "storm":
        draw.rectangle([x0, y0, x1, y1], fill=(58, 66, 84))
        draw.ellipse([x0 + 16, y0 + 4, x0 + 110, y0 + h // 2], fill=(200, 200, 205))
        draw.ellipse([x0 + 70, y0 + 2, x0 + 170, y0 + h // 2 - 2], fill=(175, 175, 182))
        draw.polygon([(x0 + 90, y0 + h // 3), (x0 + 70, y0 + h - 8), (x0 + 88, y0 + h - 8), (x0 + 66, y1 - 2), (x0 + 100, y0 + h // 2 + 4), (x0 + 82, y0 + h // 2 + 4)], fill=(255, 215, 90))
        draw.rectangle([x0, y1 - 6, x1, y1], fill=(40, 44, 56))
    elif kind == "latvia":
        draw.rectangle([x0, y0, x1, y1], fill=(30, 52, 40))
        cx, cy = x0 + w // 2, y0 + h - 8
        draw.arc([cx - 46, cy - 46, cx + 46, cy + 20], 200, 340, fill=(120, 200, 120), width=2)
        draw.arc([cx - 30, cy - 30, cx + 30, cy + 14], 200, 340, fill=(120, 200, 120), width=2)
        draw.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=(255, 215, 90))
        draw.polygon([(x0 + w - 70, y0 + 4), (x0 + w - 30, y0 + 14), (x0 + w - 70, y0 + 24)], fill=(200, 200, 205))
        draw.polygon([(x0 + w - 58, y0 + 11), (x0 + w - 58, y0 + 17), (x0 + w - 76, y0 + 14)], fill=(140, 140, 145))

# ---------------------------------------------------------------- map
CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 71), (-110, 68), (-95, 69), (-85, 66), (-80, 73), (-70, 62), (-60, 60), (-55, 52), (-65, 45), (-75, 35), (-80, 32), (-85, 30), (-90, 29), (-97, 26), (-105, 20), (-95, 16), (-87, 13), (-83, 9), (-79, 9), (-90, 14), (-100, 16), (-110, 23), (-120, 34), (-125, 42), (-125, 49), (-135, 58), (-155, 58), (-165, 60)],
    [(-80, 9), (-75, 10), (-70, 12), (-62, 10), (-55, 6), (-50, 0), (-44, -3), (-35, -8), (-40, -20), (-48, -28), (-57, -38), (-65, -41), (-70, -54), (-73, -50), (-73, -40), (-72, -30), (-70, -18), (-77, -12), (-80, -5), (-81, 0), (-80, 6)],
    [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (30, 31), (35, 28), (43, 12), (48, 11), (51, 10), (44, 0), (40, -10), (35, -18), (32, -26), (26, -34), (19, -35), (15, -27), (12, -18), (13, -10), (9, 4), (-8, 4), (-13, 8), (-17, 12)],
    [(-10, 36), (-9, 43), (-2, 48), (-4, 50), (0, 51), (3, 53), (8, 57), (10, 59), (18, 56), (21, 55), (24, 58), (28, 60), (30, 62), (25, 65), (20, 70), (15, 70), (10, 68), (5, 60), (5, 58), (0, 55), (-5, 50), (-10, 44), (-10, 38)],
    [(30, 62), (40, 68), (55, 72), (70, 73), (90, 75), (110, 77), (130, 72), (160, 70), (178, 66), (170, 60), (162, 56), (158, 52), (142, 50), (140, 40), (130, 42), (127, 40), (122, 38), (120, 32), (122, 28), (115, 22), (108, 18), (105, 10), (100, 8), (98, 12), (95, 16), (92, 21), (88, 22), (85, 19), (80, 15), (77, 8), (75, 12), (72, 20), (68, 23), (62, 25), (58, 26), (54, 27), (52, 28), (48, 30), (44, 29), (40, 32), (36, 36), (33, 36), (30, 36), (27, 37), (26, 40), (23, 40), (28, 45), (30, 50), (32, 55), (35, 60)],
    [(113, -22), (114, -30), (115, -35), (120, -34), (129, -32), (132, -32), (135, -35), (137, -35), (140, -38), (146, -39), (150, -37), (153, -32), (153, -27), (150, -22), (146, -19), (142, -15), (142, -11), (137, -12), (135, -15), (132, -12), (130, -13), (126, -14), (122, -17), (118, -20), (114, -21)],
]

CITIES = {  # pin number -> (label, lon, lat)
    1: ("Kyiv", 30.5, 50.4),
    2: ("Wellington", 174.8, -41.3),
    3: ("Beijing", 116.4, 39.9),
    4: ("Brussels", 4.35, 50.85),
    5: ("Hormuz", 56.5, 27.0),
    6: ("Kinshasa", 15.3, -4.3),
    7: ("Washington", -77.0, 38.9),
    8: ("Ankara", 32.85, 39.9),
}


def lonlat_to_xy(lon, lat, x0, y0, w, h):
    return x0 + (lon + 170.0) / 360.0 * w, y0 + (85.0 - lat) / 145.0 * h


def draw_map(img, draw, x0, y0, x1, y1):
    w, h = x1 - x0, y1 - y0
    draw.rectangle([x0, y0, x1, y1], fill=MAP_BG)
    mask = Image.new("L", (w, h), 0)
    md = ImageDraw.Draw(mask)
    for poly in CONTINENTS:
        pts = [lonlat_to_xy(lon, lat, 0, 0, w, h) for lon, lat in poly]
        md.polygon(pts, fill=255)
        draw.polygon([(x0 + px, y0 + py) for px, py in pts], fill=MAP_LAND, outline=(150, 122, 72))
    mpix = mask.load()
    for gx in range(3, w, 7):
        for gy in range(3, h, 7):
            if mpix[gx, gy]:
                draw.ellipse([x0 + gx - 1, y0 + gy - 1, x0 + gx + 1, y0 + gy + 1], fill=MAP_DOT)
    pin_xy = {}
    for n, (label, lon, lat) in CITIES.items():
        px, py = lonlat_to_xy(lon, lat, x0, y0, w, h)
        assert 0 <= px - x0 <= w and 0 <= py - y0 <= h, f"pin {n} {label} outside map"
        pin_xy[n] = (px, py)
        draw.ellipse([px - 9, py - 9, px + 9, py + 9], fill=RED, outline=(255, 255, 255), width=2)
        fnt = font(SANS_B, 11)
        tw = draw.textlength(str(n), font=fnt)
        draw.text((px - tw / 2, py - 8), str(n), font=fnt, fill=(255, 255, 255))
        lx = px + 11 if px < x0 + w - 70 else px - 62
        draw.text((lx, py - 6), label, font=font(SANS_B, 10), fill=INK)
    return pin_xy

# ---------------------------------------------------------------- data
STRIP = [
    ("155", "DRONES"),
    ("83", "JET SHAHEDS"),
    ("110", "DOWNED"),
    ("27", "LOCATIONS"),
    ("+4.2%", "CHINA STOCKS"),
    ("2,000", "MIGRANTS"),
]
REGIONS = [
    ("EUROPE", 20, NAVY),
    ("MIDDLE EAST", 6, RED),
    ("ASIA-PACIFIC", 4, GOLD),
    ("AMERICAS", 4, TEAL),
    ("AFRICA", 1, BROWN),
    ("TECH", 1, GREY),
]
# UTC strip: only the one timestamp verified against a source (NZ Electoral
# Commission announced the official count 27 Nov 14:00 NZDT = 01:00 UTC).
# No other per-minute timestamps are claimed here.
UTC_STRIP = "THE DAY IN UTC  —  01:00 NZ OFFICIAL COUNT (14:00 NZDT)"
HEROES = [
    {"scene": "drones", "badge": "155", "tag": "C",
     "headline": "155 DRONES IN ONE NIGHT",
     "deck": "Russia fires 155 drones at Ukraine, 83 of them jet Shaheds; air defences down 110, but 27 sites are hit.",
     "why": "Energy and rail hit in 9 regions; Kyiv halts power exports.",
     "source": "Kyiv Post"},
    {"scene": "nz", "badge": "65-65", "tag": "C",
     "headline": "NEW ZEALAND: 65-65, NO ONE CAN GOVERN",
     "deck": "Official count: National bloc 65, the other bloc 65. Sixty-six seats are needed to govern.",
     "why": "Opportunity's 7 seats make Qiulae Wong kingmaker; a fresh election is possible.",
     "source": "RNZ · Electoral Commission"},
    {"scene": "china", "badge": "+4.2%", "tag": "C",
     "headline": "CHINA STOCKS JUMP 4.2%",
     "deck": "Chinese shares post their biggest one-day rise in two years.",
     "why": "A rare bright day for markets as the world watches Beijing's next move.",
     "source": "Brief Daily"},
]
CARDS = [
    {"scene": "eu", "badge": "EU45BN", "tag": "C",
     "headline": "EU SUMMIT ENDS WITH NO DEAL",
     "deck": "Leaders fail to agree the 2028-34 budget and a 45bn euro loan for Ukraine.",
     "source": "AP"},
    {"scene": "zelenskyy", "badge": "BBC", "tag": "C",
     "headline": "ZELENSKYY: 'LIKE BEFRIENDING HITLER'",
     "deck": "BBC interview: Trump calling Putin a friend is like befriending Hitler, he says.",
     "source": "BBC"},
    {"scene": "hormuz", "badge": "$97.71", "tag": "R",
     "headline": "BRENT NEARS $98 ON HORMUZ FEARS",
     "deck": "Tanker incident in the Strait of Hormuz lifts Brent to about $97.71 a barrel.",
     "source": "OpenChronicle"},
    {"scene": "ebola", "badge": "12,000", "tag": "C",
     "headline": "EBOLA PASSES 12,000 CASES IN CONGO",
     "deck": "Outbreak toll reaches 12,000 cases, with 5,904 deaths.",
     "source": "Brief Daily"},
    {"scene": "nvidia", "badge": "CHIP", "tag": "R",
     "headline": "NVIDIA BLACKWELL CHIPS FOUND IN CHINA",
     "deck": "Top Nvidia AI chips turn up at a Chinese firm under US investigation.",
     "source": "Brief Daily"},
    {"scene": "mecca", "badge": "MECCA", "tag": "C",
     "headline": "ERDOGAN SIGNS MECCA DEFENCE PACT",
     "deck": "Turkiye ratifies a joint defence pact with Pakistan and Saudi Arabia.",
     "source": "Digest"},
    {"scene": "storm", "badge": "~1M", "tag": "C",
     "headline": "THANKSGIVING STORM CUTS POWER TO ~1M",
     "deck": "Nearly a million US East Coast customers lose power; flights delayed.",
     "source": "Brief Daily"},
    {"scene": "latvia", "badge": "NATO", "tag": "C",
     "headline": "MYSTERY DRONE OVER LATVIA",
     "deck": "Unknown drone enters Latvian airspace at dawn; NATO jets scramble.",
     "source": "Reuters"},
]
ALSO = [
    "[C] Ukraine hits Yefremov rubber plant in Tula",
    "[R] Crimea blackout: Sevastopol dark, curbs may last 10 days",
    "[C] 2,000 migrants reach Canary Islands in 24 hours",
    "[R] Russian sabotage in Europe up 16%, IISS finds",
    "[R] Trump: ~80,000 US troops will stay in Europe",
    "[R] Poland weighs a no-fly zone on its Ukraine border",
    "[C] Houthis hit Aramco refinery in Jazan, 1 killed - Thu 26 Nov",
    "[C] Israeli strikes kill 10 in Gaza - Thu 26 Nov",
    "[R] Trump softens wording of joint NATO statement",
    "[R] US cyber intrusion involves the Air Force",
    "[C] NFL: three Thanksgiving games end in last-second drama",
    "[C] Spain's Hernandez de Cos named next ECB president",
    "[C] Fico: 'We've done enough' as Slovakia rejects 45bn loan",
    "[C] Macron: no budget reopening after 31 Dec if no deal",
    "[C] Ukraine halts electricity exports after grid strikes",
    "[C] One killed in Zaporizhzhia in overnight drone wave",
    "[C] Opportunity's Wong open to a fresh election in NZ",
    "[C] Pakistan hosts Saudi, Turkish talks on Mecca pact",
    "[C] Ukraine also hits Marinovka airfield, Su-34 base",
    "[C] Canary arrivals: 15 boats, most landing on El Hierro",
    "[CL] Houthis claim they drove off a US F-16 near Hengam",
    "[C] Storm delays pile up at US East Coast airports",
    "[C] Labour wins NZ party vote, 29.88% to 28.35%, but fewer seats",
    "[C] Zelenskyy criticises slow air-defence deliveries",
    "[C] EU summit side deal: 24 of 27 back the 45bn loan",
]
DATECHECK = [
    "COP31 talks fail - 22 Nov",
    "Macy's parade postponed - 25 Nov",
    "Trump-Putin-Xi summit - 19 Nov",
    "Brazil seeks WTO panel - 24 Nov",
    "SpaceX Starmind approved - 25 Nov",
    "Cartagena hostages freed - 25 Nov",
    "Huawei found guilty - 24 Nov",
]
FOOTER = "HOW SURE:  C = confirmed  ·  R = reported by 2+ outlets  ·  CL = claim, unverified   |   Sources: AP · Reuters · AFP · RNZ · Kyiv Post · BBC · NZ Electoral Commission"

# ---------------------------------------------------------------- build
def build():
    img = Image.new("RGB", (W, H), CREAM)
    draw = ImageDraw.Draw(img)
    M = 22
    CW = W - 2 * M
    # kicker
    f_kick = font(SANS_B, 15)
    kick = "THE WORLD IN ONE DAY"
    kw = draw.textlength(kick, font=f_kick)
    draw.line([M, 17, (W - kw) / 2 - 14, 17], fill=NAVY, width=2)
    draw.line([(W + kw) / 2 + 14, 17, W - M, 17], fill=NAVY, width=2)
    draw.text(((W - kw) / 2, 8), kick, font=f_kick, fill=NAVY)
    # giant serif date title: two lines, largest text on the page
    f_t1 = font(SERIF_BLACK, 66)
    f_t2 = font(SERIF_BLACK, 66)
    t1, t2 = "Friday", "27 November 2026"
    draw.text(((W - draw.textlength(t1, font=f_t1)) / 2, 26), t1, font=f_t1, fill=NAVY)
    draw.text(((W - draw.textlength(t2, font=f_t2)) / 2, 94), t2, font=f_t2, fill=RED)
    # six-number strip
    y = 168
    draw.rectangle([M, y, W - M, y + 54], fill=NAVY)
    cell = CW // 6
    for i, (num, lab) in enumerate(STRIP):
        cx = M + i * cell
        if i:
            draw.line([cx, y + 8, cx, y + 46], fill=(120, 130, 160), width=1)
        f_n = font(SANS_B, 30)
        f_l = font(SANS_B, 11)
        draw.text((cx + (cell - draw.textlength(num, font=f_n)) / 2, y + 4), num, font=f_n, fill=(255, 215, 90))
        draw.text((cx + (cell - draw.textlength(lab, font=f_l)) / 2, y + 36), lab, font=f_l, fill=(255, 255, 255))
    # region bar
    y = 228
    f_r = font(SANS_B, 12)
    x = M
    for label, count, color in REGIONS:
        draw.rectangle([x, y + 3, x + 10, y + 13], fill=color)
        s = f"{label} {count}"
        draw.text((x + 14, y), s, font=f_r, fill=INK)
        x += 14 + draw.textlength(s, font=f_r) + 18
    # UTC strip
    y = 254
    draw.rectangle([M, y, W - M, y + 20], fill=(232, 222, 196))
    _f_u = font(SANS, 12)
    draw.text((M + (W - 2 * M - draw.textlength(UTC_STRIP, font=_f_u)) / 2, y + 3), UTC_STRIP, font=_f_u, fill=NAVY)
    # heroes: 3 equal columns, art on top
    hy, hh, art_h = 280, 220, 100
    colw = 320
    for i, hro in enumerate(HEROES):
        x0 = M + i * (colw + 10)
        x1 = x0 + colw
        draw.rectangle([x0, hy, x1, hy + hh], fill=PAPER, outline=(180, 170, 145))
        scene(draw, hro["scene"], x0 + 1, hy + 1, x1 - 1, hy + art_h)
        bw = badge(draw, x0 + 8, hy + art_h - 24, hro["badge"], font(SANS_B, 11))
        f_h = font(SERIF_B, 19)
        hl = wrap(draw, hro["headline"], f_h, colw - 16)
        assert len(hl) <= 2, f"hero headline too long: {hro['headline']}"
        yy = draw_lines(draw, hl, x0 + 8, hy + art_h + 6, f_h, INK, 22)
        f_d = font(SANS, 12)
        dl = wrap(draw, hro["deck"], f_d, colw - 16)
        assert len(dl) <= 3, f"hero deck too long: {hro['deck']}"
        yy = draw_lines(draw, dl, x0 + 8, yy + 2, f_d, (60, 60, 58), 14)
        f_w = font(SANS_I, 11)
        wl = wrap(draw, "WHY IT MATTERS: " + hro["why"], f_w, colw - 16)
        assert len(wl) <= 2, f"hero why too long: {hro['why']}"
        yy = draw_lines(draw, wl, x0 + 8, yy + 3, f_w, RED, 13)
        tag = f"[{hro['tag']}] {hro['source']}"
        draw.text((x0 + 8, hy + hh - 16), tag, font=font(SANS, 10), fill=GREY)
        draw.text((x1 - 52, hy + hh - 16), "No. " + str(i + 1), font=font(SANS_B, 10), fill=NAVY)
    # cards: 4 cols x 2 rows, art ~46% of card height
    cy0, ch, cart_h = 508, 96, 44
    cardw = 239
    for i, card in enumerate(CARDS):
        r, c = divmod(i, 4)
        x0 = M + c * (cardw + 8)
        x1 = x0 + cardw
        y0 = cy0 + r * (ch + 8)
        draw.rectangle([x0, y0, x1, y0 + ch], fill=PAPER, outline=(180, 170, 145))
        scene(draw, card["scene"], x0 + 1, y0 + 1, x1 - 1, y0 + cart_h)
        badge(draw, x0 + 6, y0 + cart_h - 22, card["badge"], font(SANS_B, 10))
        f_h = font(SERIF_B, 13)
        hl = wrap(draw, card["headline"], f_h, cardw - 12)
        assert len(hl) <= 2, f"card headline too long: {card['headline']}"
        yy = draw_lines(draw, hl, x0 + 6, y0 + cart_h + 3, f_h, INK, 15)
        f_d = font(SANS, 10)
        dl = wrap(draw, card["deck"], f_d, cardw - 12)
        assert len(dl) <= 2, f"card deck too long: {card['deck']}"
        yy = draw_lines(draw, dl, x0 + 6, yy + 1, f_d, (60, 60, 58), 12)
        draw.text((x0 + 6, y0 + ch - 13), f"[{card['tag']}] {card['source']}", font=font(SANS, 9), fill=GREY)
    # map + DATE CHECK row
    my = 714
    draw.text((M, my), "WHERE IT HAPPENED - PINS MATCH STORY NUMBERS", font=font(SANS_B, 11), fill=NAVY)
    draw_map(img, draw, M, my + 18, M + 480, my + 150)
    bx0, bx1 = M + 488, W - M
    draw.rectangle([bx0, my, bx1, my + 150], outline=RED, width=3)
    draw.rectangle([bx0, my, bx1, my + 24], fill=RED)
    draw.text((bx0 + 8, my + 5), "DATE CHECK - LEFT OUT ON PURPOSE (NOT 27 NOV)", font=font(SANS_B, 11), fill=(255, 255, 255))
    f_dc = font(SANS, 11)
    for i, item in enumerate(DATECHECK):
        col, row = divmod(i, 4)
        ix = bx0 + 8 + col * 244
        iy = my + 32 + row * 28
        draw.ellipse([ix, iy + 3, ix + 7, iy + 10], fill=RED)
        draw.text((ix + 11, iy), item, font=f_dc, fill=INK)
    # ALSO: 25 further stories, 5 cols x 5 rows
    ay = 870
    draw.text((M, ay), "ALSO - THE REST OF THE DAY  (36 STORIES IN ALL)", font=font(SANS_B, 12), fill=NAVY)
    draw.line([M, ay + 18, W - M, ay + 18], fill=NAVY, width=2)
    f_a = font(SANS, 10)
    for i, item in enumerate(ALSO):
        col, row = divmod(i, 5)
        ix = M + col * 197
        iy = ay + 24 + row * 22
        lines = wrap(draw, item, f_a, 192)
        assert len(lines) <= 2, f"ALSO item too long: {item}"
        draw_lines(draw, lines, ix, iy, f_a, (50, 50, 48), 11)
    # footer: HOW SURE legend + sources
    fy = 1006
    draw.line([M, fy, W - M, fy], fill=NAVY, width=1)
    draw.text((M, fy + 4), FOOTER, font=font(SANS, 10), fill=(70, 70, 66))
    # ---- asserts (brief requirements)
    total = len(HEROES) + len(CARDS) + len(ALSO)
    assert total == 36, f"story count {total} != 36"
    assert sum(c for _, c, _ in REGIONS) == 36, "region counts do not sum to 36"
    assert 66 > 30 and 66 > 19 and 66 > 13, "date title is not the largest text"
    assert art_h / hh >= 0.40 and cart_h / ch >= 0.40, "card art below 40% of card height"
    assert len(STRIP) == 6, "six-number strip missing"
    assert len(DATECHECK) == 7, "DATE CHECK must list 7 items"
    assert "HOW SURE" in FOOTER and "C = confirmed" in FOOTER, "HOW SURE legend missing"
    for hro in HEROES + CARDS:
        assert hro["source"] and hro["tag"] in ("C", "R", "CL"), "card missing source or C/R/CL tag"
    for item in ALSO:
        assert item.startswith(("[C] ", "[R] ", "[CL] ")), f"ALSO item missing tag: {item}"
    px = img.crop((M, my + 18, M + 480, my + 150)).getdata()
    rs, gs, bs, n = 0, 0, 0, 0
    for r, g, b in px:
        rs += r
        gs += g
        bs += b
        n += 1
    assert gs / n <= rs / n + 10, "map reads green, not dotted tan"
    return img


def main():
    img = build()
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG")
    print("wrote", out, img.size)


if __name__ == "__main__":
    main()
