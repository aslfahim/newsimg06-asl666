#!/usr/bin/env python3
"""Comic-book front page: the world news of Sunday 6 December 2026.

Draws a graphic-novel splash page (1024x1024) with 44 numbered story
panels: 4 big lead panels with drawn scenes plus 40 small panels across
6 continents. All facts come from the verified research for 6 Dec 2026.
Deterministic: no randomness, no timestamps, fixed fonts.
"""
import os

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

# --- palette: comic-book paper, ink and continent colours -----------------
PAPER = (255, 248, 231)
INK = (17, 17, 17)
RED = (214, 40, 40)
YELLOW = (255, 205, 0)
BLUE = (29, 78, 216)
SKY = (135, 206, 235)
WHITE = (255, 255, 255)
GREY = (90, 90, 90)
LIGHT_GREY = (220, 214, 200)

CONTINENT = {
    "NA": ("N. AMERICA", (29, 78, 216)),
    "SA": ("S. AMERICA", (21, 128, 61)),
    "EU": ("EUROPE", (124, 58, 237)),
    "AF": ("AFRICA", (234, 88, 12)),
    "AS": ("ASIA", (220, 38, 38)),
    "OC": ("OCEANIA", (14, 116, 144)),
    "WD": ("WORLD", (100, 100, 100)),
}

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_MAST = font("DejaVuSans-Bold.ttf", 56)
F_DATE = font("DejaVuSans-Bold.ttf", 27)
F_STRIP = font("DejaVuSans-Bold.ttf", 13)
F_LEAD = font("DejaVuSans-Bold.ttf", 19)
F_LEAD_SUB = font("DejaVuSans.ttf", 13)
F_BIG = font("DejaVuSans-Bold.ttf", 30)
F_SMALL = font("DejaVuSans-Bold.ttf", 12)
F_SUB = font("DejaVuSans.ttf", 10)
F_TAG = font("DejaVuSans-Bold.ttf", 10)
F_FOOT = font("DejaVuSans-Bold.ttf", 13)
F_FOOT2 = font("DejaVuSans.ttf", 12)


def wrap(draw, text, fnt, width):
    """Greedy word wrap; returns list of lines that fit `width` pixels."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def halftone(draw, x0, y0, x1, y1, step=16, r=2, colour=LIGHT_GREY):
    """Classic comic halftone dot field inside a rectangle."""
    for y in range(y0 + step // 2, y1, step):
        for x in range(x0 + step // 2, x1, step):
            draw.ellipse([x - r, y - r, x + r, y + r], fill=colour)


def burst(draw, cx, cy, r_out, r_in, points, fill, outline=INK, width=3):
    """Starburst polygon (POW! badge) centred at (cx, cy)."""
    import math

    pts = []
    for i in range(points * 2):
        ang = math.pi * i / points - math.pi / 2
        r = r_out if i % 2 == 0 else r_in
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    draw.polygon(pts, fill=fill, outline=outline, width=width)
    return pts


# --- the 40 small stories: (headline, sub-fact, continent code) ----------
SMALL = [
    ("80+ hurt in Hezbollah protests", "Protests to go on 'indefinitely'", "AS"),
    ("IDF kills two Hamas men in Gaza", "Khan Yunis and Gaza City", "AS"),
    ("Gaza floods swamp tent camps", "Tent camps swamped", "AS"),
    ("Al-Sharaa unveils a new Syria", "Doha Forum", "AS"),
    ("UK spy chief warns of 'unpeace'", "Doha Forum speech", "EU"),
    ("Iran-Saudi FMs meet in Doha", "Araghchi meets Prince Faisal", "AS"),
    ("EU: Russia strikes may be war crimes", "Strikes kill 8 in Ukraine", "EU"),
    ("Ultra-Orthodox weigh Eisenkot deal", "Coalition talks", "AS"),
    ("Spain: PP wins; Sanchez quits", "PP wins with Vox", "EU"),
    ("Greece tax site hit by cyber-attack", "Site briefly offline", "EU"),
    ("France to halve Russian visas in 2027", "Tourist visas cut by half", "EU"),
    ("Nobel Week Lights glow in Stockholm", "19 installations", "EU"),
    ("Devils join St Nicholas in Czechia", "St Nicholas tradition", "EU"),
    ("Albania probes ex-defence minister", "Corruption probe", "EU"),
    ("Canada PM to get Charlemagne Prize", "For strengthening EU ties", "NA"),
    ("Dozens killed in Plateau raids", "Barkin Ladi villages", "AF"),
    ("Fighting nears Uvira in DR Congo", "Rebel takeover feared", "AF"),
    ("Uganda hands EASF chair to Sudan", "Kampala meeting", "AF"),
    ("2 South Africans dead in Reko Diq", "Attack in Pakistan", "AF"),
    ("Gambia turnout falls to 69%", "Was 89% in 2021", "AF"),
    ("China tests satellite missile defence", "Reuters exclusive; Oct test", "AS"),
    ("TSMC breaks ground on 5th Arizona fab", "Trump attends", "NA"),
    ("Nvidia delays 10-Q filing", "Control weaknesses cited", "NA"),
    ("Taiwan premier blocks budget, 11th time", "NT$1tn spending blocked", "AS"),
    ("India RBI lifts repo rate to 6%", "Up 50bp", "AS"),
    ("Mehndi joins UNESCO heritage list", "UNESCO list", "AS"),
    ("Kim Jong Un visits China", "Kim-Xi talks in Beijing", "AS"),
    ("Surfer dies in shark attack", "Eastern Australia", "OC"),
    ("Tiger escapes zoo; drones join hunt", "Drones, commandos, goats", "AS"),
    ("Azores floods injure 5", "Dozens displaced", "EU"),
    ("US executes Fort Hood attacker", "First since 1961", "NA"),
    ("Waltz named press secretary", "From January", "NA"),
    ("US payrolls fell 6,000 in Nov", "November jobs", "NA"),
    ("US stocks to trade 23 hours a day", "From 6 Dec, 5 days a week", "NA"),
    ("Bitcoin falls below $42,000", "First time in 3 years", "WD"),
    ("Chef dies after NYC subway attack", "Boy, 12, charged; march held", "NA"),
    ("SpaceX launches spy satellites", "For US spy agency NRO", "NA"),
    ("El Nino rains kill 34 in Ecuador", "Emergencies declared", "SA"),
    ("Gaia maps 2 billion stars", "Half of 11-year dataset", "EU"),
    ("Chelsea beat 10-man Liverpool 3-0", "Barcola sent off; Chelsea 6th", "EU"),
]

# --- the 4 lead stories: (headline, sub-fact, big figure, continent) -----
LEADS = [
    ("F-16 DOWN NEAR HORMUZ", "Jet crashed 4 Dec off Oman; pilot ejected, rescued",
     "PILOT SAFE", "AS"),
    ("GAMBIA VOTES WITH MARBLES", "Barrow 49.04% (35,252) vs Darboe 29.81%",
     "49.04%", "AF"),
    ("EISENKOT'S MIDNIGHT DEADLINE", "Deadline: Sunday night",
     "48 / 61", "AS"),
    ("HADJAR'S MAIDEN F1 POLE", "1:23.956 in Abu Dhabi; 58 laps Sunday",
     "1:23.956", "AS"),
]


def draw_scene(draw, kind, x0, y0, w, h):
    """A bold flat-colour comic scene inside a lead panel's picture box."""
    if kind == 0:  # F-16 over the sea, parachute above
        draw.rectangle([x0, y0, x0 + w, y0 + h], fill=SKY)
        draw.ellipse([x0 + w - 52, y0 + 8, x0 + w - 16, y0 + 44], fill=YELLOW, outline=INK, width=2)
        draw.rectangle([x0, y0 + h - 26, x0 + w, y0 + h], fill=(30, 90, 160))
        draw.arc([x0 + 8, y0 + h - 40, x0 + w - 8, y0 + h - 6], 180, 360, fill=WHITE, width=2)
        # parachute
        px, py = x0 + 52, y0 + 12
        draw.pieslice([px - 26, py - 6, px + 26, py + 26], 180, 360, fill=RED, outline=INK, width=2)
        draw.line([px - 26, py + 20, px, py + 44], fill=INK, width=2)
        draw.line([px + 26, py + 20, px, py + 44], fill=INK, width=2)
        draw.ellipse([px - 5, py + 44, px + 5, py + 54], fill=INK)
        # jet
        jx, jy = x0 + w - 150, y0 + h - 62
        draw.polygon([(jx, jy + 10), (jx + 70, jy), (jx + 118, jy + 8), (jx + 70, jy + 16),
                      (jx + 26, jy + 16)], fill=(120, 120, 120), outline=INK, width=2)
        draw.polygon([(jx + 46, jy), (jx + 66, jy - 16), (jx + 78, jy)], fill=(120, 120, 120),
                     outline=INK, width=2)
        draw.polygon([(jx + 96, jy + 16), (jx + 112, jy + 30), (jx + 96, jy + 16)],
                     fill=(120, 120, 120), outline=INK, width=2)
    elif kind == 1:  # ballot box with marbles
        draw.rectangle([x0, y0, x0 + w, y0 + h], fill=(178, 222, 160))
        bx, by = x0 + w // 2 - 46, y0 + h - 66
        draw.rectangle([bx, by, bx + 92, by + 56], fill=(150, 100, 50), outline=INK, width=3)
        draw.rectangle([bx - 8, by - 12, bx + 100, by + 2], fill=(120, 76, 36), outline=INK, width=3)
        draw.rectangle([bx + 36, by - 8, bx + 56, by - 2], fill=INK)
        for i, (mx, my, col) in enumerate([
                (bx - 4, by - 24, RED), (bx + 26, by - 30, BLUE),
                (bx + 56, by - 26, YELLOW), (bx + 84, by - 22, (21, 128, 61))]):
            draw.ellipse([mx - 11, my - 11, mx + 11, my + 11], fill=col, outline=INK, width=2)
            draw.ellipse([mx - 4, my - 6, mx + 2, my], fill=WHITE)
    elif kind == 2:  # parliament building and midnight clock
        draw.rectangle([x0, y0, x0 + w, y0 + h], fill=(30, 41, 59))
        draw.ellipse([x0 + w - 46, y0 + 8, x0 + w - 14, y0 + 40], fill=(240, 240, 220), outline=INK, width=2)
        bx, by = x0 + 30, y0 + h - 62
        draw.polygon([(bx, by), (bx + 120, by), (bx + 104, by - 34), (bx + 16, by - 34)],
                     fill=(200, 180, 140), outline=INK, width=2)
        for cx in range(bx + 14, bx + 112, 22):
            draw.rectangle([cx, by - 30, cx + 10, by], fill=WHITE, outline=INK, width=2)
        cx, cy, r = x0 + w // 2 + 52, y0 + 34, 30
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=WHITE, outline=INK, width=3)
        for ang in range(0, 360, 30):
            import math
            x1 = cx + (r - 5) * math.cos(math.radians(ang))
            y1 = cy + (r - 5) * math.sin(math.radians(ang))
            x2 = cx + (r - 1) * math.cos(math.radians(ang))
            y2 = cy + (r - 1) * math.sin(math.radians(ang))
            draw.line([x1, y1, x2, y2], fill=INK, width=2)
        draw.line([cx, cy, cx, cy - r + 9], fill=INK, width=3)
        draw.line([cx, cy, cx + 7, cy - r + 15], fill=RED, width=3)
        draw.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=INK)
    else:  # F1 car and chequered flag
        draw.rectangle([x0, y0, x0 + w, y0 + h], fill=(60, 60, 60))
        draw.rectangle([x0, y0 + h - 30, x0 + w, y0 + h - 8], fill=(40, 40, 40))
        for i in range(0, w, 26):
            draw.line([x0 + i, y0 + h - 19, x0 + i + 13, y0 + h - 19], fill=YELLOW, width=3)
        fx, fy = x0 + w - 66, y0 + 8
        draw.line([fx, fy, fx, fy + 44], fill=INK, width=3)
        for r in range(2):
            for c in range(3):
                col = INK if (r + c) % 2 == 0 else WHITE
                draw.rectangle([fx + 2 + c * 12, fy + r * 12, fx + 14 + c * 12, fy + 12 + r * 12],
                               fill=col, outline=INK, width=1)
        cx, cy = x0 + 30, y0 + h - 52
        draw.polygon([(cx, cy + 12), (cx + 26, cy), (cx + 110, cy + 2), (cx + 150, cy + 10),
                      (cx + 150, cy + 22), (cx + 110, cy + 24), (cx + 26, cy + 24)],
                     fill=RED, outline=INK, width=2)
        draw.polygon([(cx + 46, cy), (cx + 62, cy - 14), (cx + 78, cy)], fill=RED, outline=INK, width=2)
        for wx in (cx + 34, cx + 122):
            draw.ellipse([wx - 11, cy + 12, wx + 11, cy + 34], fill=INK, outline=WHITE, width=2)
            draw.ellipse([wx - 4, cy + 19, wx + 4, cy + 27], fill=GREY)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    halftone(d, 0, 0, W, H)

    # --- masthead ---------------------------------------------------------
    d.rectangle([0, 0, W, 24], fill=INK)
    d.text((12, 4), "SUNDAY EDITION  -  No. 340  -  PRICE: ONE DAY OF NEWS",
           font=F_STRIP, fill=YELLOW)
    d.text((W - 12, 4), "6 DEC 2026", font=F_STRIP, fill=YELLOW, anchor="ra")
    d.rectangle([0, 24, W, 124], fill=RED, outline=INK, width=3)
    d.rectangle([0, 24, W, 30], fill=YELLOW)
    title = "THE WORLD IN ONE DAY"
    d.text((W // 2, 62), title, font=F_MAST, fill=WHITE, anchor="mm",
           stroke_width=2, stroke_fill=INK)
    d.text((W // 2, 104), "SUNDAY 6 DECEMBER 2026  -  44 STORIES  -  6 CONTINENTS",
           font=F_DATE, fill=YELLOW, anchor="mm", stroke_width=1, stroke_fill=INK)

    # --- 4 lead panels ----------------------------------------------------
    lead_y, lead_h = 132, 198
    lead_w = (W - 20 - 3 * 8) // 4
    for i, (head, sub, big, cont) in enumerate(LEADS):
        x0 = 10 + i * (lead_w + 8)
        y0 = lead_y
        d.rectangle([x0, y0, x0 + lead_w, y0 + lead_h], fill=WHITE, outline=INK, width=4)
        draw_scene(d, i, x0 + 4, y0 + 4, lead_w - 8, 96)
        d.rectangle([x0, y0 + 100, x0 + lead_w, y0 + 100 + 4], fill=INK)
        # number badge
        bx, by = x0 + 20, y0 + 116
        d.ellipse([bx - 15, by - 15, bx + 15, by + 15], fill=YELLOW, outline=INK, width=3)
        d.text((bx, by), str(i + 1), font=F_LEAD, fill=INK, anchor="mm")
        # big figure in the scene corner
        d.text((x0 + lead_w - 8, y0 + 88), big, font=F_BIG, fill=YELLOW, anchor="rb",
               stroke_width=2, stroke_fill=INK)
        for j, line in enumerate(wrap(d, head, F_LEAD, lead_w - 44)):
            d.text((x0 + 40, y0 + 108 + j * 21), line, font=F_LEAD, fill=INK)
        n_head = len(wrap(d, head, F_LEAD, lead_w - 44))
        sub_y = y0 + 108 + n_head * 21 + 2
        # only 2 sub lines fit under a 2-line head, 1 under a 3-line head
        max_sub = 2 if n_head <= 2 else 1
        for j, line in enumerate(wrap(d, sub, F_LEAD_SUB, lead_w - 16)[:max_sub]):
            d.text((x0 + 8, sub_y + j * 16), line, font=F_LEAD_SUB, fill=GREY)
    # (no badge on the leads: the burst covered the date line and the
    # continent tags covered the sub-text; the footer key covers regions)

    # --- 40 small panels: 8 columns x 5 rows -----------------------------
    gx, gy = 10, 338
    cw, ch, gap = 118, 115, 8
    for idx, (head, sub, cont) in enumerate(SMALL):
        r, c = divmod(idx, 8)
        x0 = gx + c * (cw + gap)
        y0 = gy + r * (ch + gap)
        label, col = CONTINENT[cont]
        d.rectangle([x0, y0, x0 + cw, y0 + ch], fill=WHITE, outline=INK, width=3)
        d.rectangle([x0 + 3, y0 + 3, x0 + cw - 3, y0 + 21], fill=col)
        d.text((x0 + 8, y0 + 12), str(idx + 5), font=F_TAG, fill=WHITE, anchor="lm")
        d.text((x0 + cw - 6, y0 + 12), label, font=F_TAG, fill=WHITE, anchor="rm")
        lines = wrap(d, head, F_SMALL, cw - 12)[:3]
        for j, line in enumerate(lines):
            d.text((x0 + 6, y0 + 28 + j * 15), line, font=F_SMALL, fill=INK)
        sub_lines = wrap(d, sub, F_SUB, cw - 12)[:2]
        for j, line in enumerate(sub_lines):
            d.text((x0 + 6, y0 + 28 + len(lines) * 15 + 3 + j * 13), line,
                   font=F_SUB, fill=GREY)

    # --- footer: date check + region key ----------------------------------
    fy = 954
    d.rectangle([0, fy, W, H], fill=INK)
    d.text((12, fy + 8), "DATE CHECK: SUNDAY 6 DECEMBER 2026 - every story above was reported 5-6 Dec 2026.",
           font=F_FOOT, fill=YELLOW)
    d.text((12, fy + 30),
           "44 numbered panels: 4 leads + 40 stories from North America, South America, Europe, Africa, Asia and Oceania.",
           font=F_FOOT2, fill=WHITE)
    kx = 12
    for code in ("NA", "SA", "EU", "AF", "AS", "OC"):
        label, col = CONTINENT[code]
        d.rectangle([kx, fy + 52, kx + 12, fy + 64], fill=col, outline=WHITE, width=1)
        d.text((kx + 16, fy + 58), label, font=F_FOOT2, fill=WHITE, anchor="lm")
        kx += 16 + d.textlength(label, font=F_FOOT2) + 18
    d.text((W - 12, fy + 58), "THE WORLD IN ONE DAY", font=F_FOOT, fill=YELLOW, anchor="rm")

    img.save(OUT, format="PNG", optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
