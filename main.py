#!/usr/bin/env python3
"""World's Worst Guard Dog: The Snack Heist — one wordless comedy image.

A proud guard dog lifts a smug raccoon up to the cookie jar like a
cheerleading stunt, tail wagging, while snacks spill everywhere.
Drawn procedurally with Pillow at 2x and downscaled for clean edges.
Writes /output/entry.png (or $MAKEFUN_OUTPUT_DIR/entry.png), 1024x1024.
"""
import math
import os
from PIL import Image, ImageDraw

SS = 2
W = 1024 * SS


def s(v):
    return v * SS


def box(x0, y0, x1, y1):
    return [s(x0), s(y0), s(x1), s(y1)]


def pts(seq):
    return [(s(x), s(y)) for x, y in seq]


INK = (58, 38, 28)
CREAM = (255, 243, 214)


def ell(d, b, fill, outline=INK, width=7):
    d.ellipse(box(*b), fill=fill, outline=outline, width=s(width))


def rrect(d, b, r, fill, outline=INK, width=7):
    d.rounded_rectangle(box(*b), radius=s(r), fill=fill, outline=outline, width=s(width))


def poly(d, seq, fill, outline=INK, width=7):
    d.polygon(pts(seq), fill=fill)
    if outline:
        d.line(pts(seq + [seq[0]]), fill=outline, width=s(width), joint="curve")


def line(d, seq, fill=INK, width=8):
    d.line(pts(seq), fill=fill, width=s(width), joint="curve")


def arc(d, b, a0, a1, fill=INK, width=8):
    d.arc(box(*b), a0, a1, fill=fill, width=s(width))


def circle(d, cx, cy, r, fill, outline=INK, width=6):
    ell(d, (cx - r, cy - r, cx + r, cy + r), fill, outline, width)


def cookie(d, cx, cy, r, angle=0):
    circle(d, cx, cy, r, (222, 164, 92), INK, 5)
    for dx, dy in [(-0.4, -0.25), (0.3, -0.45), (0.05, 0.15), (-0.25, 0.45), (0.5, 0.35)]:
        ca, sa = math.cos(angle), math.sin(angle)
        x = cx + (dx * ca - dy * sa) * r
        y = cy + (dx * sa + dy * ca) * r
        circle(d, x, y, max(4, r * 0.16), (92, 52, 30), None, 1)


def heart(d, cx, cy, r, fill=(244, 114, 140)):
    circle(d, cx - r * 0.45, cy - r * 0.25, r * 0.55, fill, None, 1)
    circle(d, cx + r * 0.45, cy - r * 0.25, r * 0.55, fill, None, 1)
    poly(d, [(cx - r * 0.95, cy), (cx + r * 0.95, cy), (cx, cy + r * 1.25)], fill, None)


def star(d, cx, cy, r, fill=(255, 201, 60)):
    seq = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        seq.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    poly(d, seq, fill, INK, 4)


def main():
    img = Image.new("RGB", (W, W), (255, 236, 199))
    d = ImageDraw.Draw(img)

    # --- kitchen wall: warm bands + tiles ---
    for i in range(24):
        t = i / 23
        col = (int(255 - 18 * t), int(240 - 34 * t), int(205 - 42 * t))
        d.rectangle(box(0, i * 34, 1024, i * 34 + 34), fill=col)
    for x in range(0, 1025, 128):
        line(d, [(x, 470), (x, 800)], (232, 196, 150), 3)
    for y in (545, 620, 695, 770):
        line(d, [(0, y), (1024, y)], (232, 196, 150), 3)

    # window with moon (top-left), night heist
    rrect(d, (48, 52, 300, 330), 26, (38, 52, 96), INK, 9)
    line(d, [(174, 52), (174, 330)], INK, 8)
    line(d, [(48, 191), (300, 191)], INK, 8)
    circle(d, 118, 122, 42, (255, 232, 150), None, 1)
    circle(d, 140, 108, 38, (38, 52, 96), None, 1)
    for x, y, r in [(232, 100, 7), (262, 152, 5), (96, 262, 6), (240, 262, 8), (128, 300, 5)]:
        star(d, x, y, r * 2, (255, 240, 180))
    # curtain blobs
    poly(d, [(48, 52), (112, 52), (84, 210), (48, 250)], (224, 92, 92))
    poly(d, [(300, 52), (238, 52), (266, 210), (300, 250)], (224, 92, 92))

    # hanging lamp
    line(d, [(560, 0), (560, 84)], INK, 7)
    poly(d, [(492, 150), (628, 150), (588, 80), (532, 80)], (64, 145, 150))
    circle(d, 560, 162, 26, (255, 224, 130), INK, 5)
    for ang in (35, 65, 90, 115, 145):
        a = math.radians(ang)
        line(d, [(560 + 52 * math.cos(a), 168 + 40 * math.sin(a)),
                 (560 + 78 * math.cos(a), 168 + 62 * math.sin(a))], (246, 190, 80), 7)

    # floor
    d.rectangle(box(0, 812, 1024, 1024), fill=(196, 132, 84))
    line(d, [(0, 812), (1024, 812)], INK, 8)
    for x in range(-200, 1200, 190):
        line(d, [(x, 1024), (x + 120, 812)], (168, 106, 64), 5)
    ell(d, (120, 918, 700, 1006), (238, 178, 128), (168, 106, 64), 5)  # rug

    # --- counter (right) ---
    rrect(d, (612, 540, 1024, 596), 14, (120, 76, 52), INK, 8)          # top
    d.rectangle(box(636, 596, 1024, 812), fill=(84, 140, 148))
    d.rectangle(box(636, 596, 1024, 812), outline=INK, width=s(8))
    for x0 in (660, 812):
        rrect(d, (x0, 626, x0 + 132, 782), 16, (98, 160, 166), INK, 6)
        circle(d, x0 + 108, 704, 11, (255, 201, 60), INK, 4)
    # snack bags + bowl on counter
    poly(d, [(640, 540), (652, 452), (716, 452), (728, 540)], (240, 130, 60))
    ell(d, (664, 478, 704, 518), (255, 226, 160), INK, 5)
    poly(d, [(946, 540), (958, 466), (1012, 466), (1024, 540)], (120, 190, 110))
    ell(d, (966, 492, 1004, 528), (240, 255, 220), INK, 5)

    # cookie jar, lid flying off, cookies bursting out (right, high)
    rrect(d, (788, 372, 948, 542), 34, (196, 232, 238), INK, 8)
    ell(d, (788, 352, 948, 402), (222, 244, 248), INK, 7)
    for cx, cy, r in [(838, 468, 34), (902, 500, 30), (884, 430, 27)]:
        cookie(d, cx, cy, r, 0.6)
    # flying lid + motion arcs
    ell(d, (948, 268, 1036, 322), (224, 92, 92), INK, 7)
    circle(d, 992, 282, 13, (255, 201, 60), INK, 4)
    arc(d, (920, 300, 1010, 390), 300, 70, (150, 110, 80), 7)
    arc(d, (896, 276, 1010, 390), 310, 55, (150, 110, 80), 6)
    cookie(d, 770, 330, 30, 0.4)
    cookie(d, 966, 398, 26, 1.1)
    cookie(d, 736, 432, 24, 0.2)

    # --- dog tail (wagging, left) ---
    tail = [(272, 736), (196, 716), (138, 660), (112, 586)]
    line(d, tail, INK, 66)
    line(d, tail, (246, 190, 80), 52)
    circle(d, 112, 586, 26, (246, 190, 80), INK, 6)
    for b, a0, a1 in [((18, 548, 210, 760), 120, 190), ((8, 600, 230, 840), 125, 185)]:
        arc(d, b, a0, a1, (170, 120, 70), 8)

    # --- dog body standing on hind legs ---
    GOLD = (246, 190, 80)
    GOLD_D = (222, 158, 62)
    # hind legs + feet
    poly(d, [(300, 760), (372, 760), (362, 918), (292, 918)], GOLD)
    poly(d, [(452, 760), (524, 760), (540, 918), (466, 918)], GOLD)
    ell(d, (252, 896, 400, 962), GOLD, INK, 7)
    ell(d, (436, 896, 584, 962), GOLD, INK, 7)
    for x in (306, 340, 492, 526):
        line(d, [(x, 910), (x, 940)], INK, 6)
    # body
    ell(d, (238, 470, 592, 838), GOLD, INK, 8)
    ell(d, (322, 580, 512, 812), (255, 232, 180), None, 1)  # belly
    # guard vest (blue, open) — he's on duty!
    poly(d, [(258, 520), (352, 560), (330, 790), (262, 730)], (58, 92, 168))
    poly(d, [(572, 520), (478, 560), (500, 790), (568, 730)], (58, 92, 168))
    star(d, 302, 620, 26)
    star(d, 530, 620, 26)

    # raised front legs lifting the raccoon (cheer stunt)
    line(d, [(520, 560), (640, 408)], GOLD, 62)
    line(d, [(520, 560), (640, 408)], INK, 68)  # outline pass under? redrawn below
    line(d, [(520, 560), (640, 408)], GOLD, 54)
    line(d, [(470, 590), (700, 452)], INK, 68)
    line(d, [(470, 590), (700, 452)], GOLD_D, 54)
    # paws cupping raccoon feet
    ell(d, (596, 366, 690, 430), GOLD, INK, 7)
    ell(d, (660, 414, 754, 478), GOLD_D, INK, 7)

    # --- dog head: huge dopey grin, looking up proudly ---
    # ears
    ell(d, (196, 300, 300, 540), GOLD_D, INK, 8)
    ell(d, (520, 300, 624, 540), GOLD_D, INK, 8)
    ell(d, (410, 238, 410 + 0, 238), GOLD, None, 1)
    circle(d, 415, 392, 168, GOLD, INK, 8)
    # guard cap
    arc(d, (272, 222, 558, 420), 180, 360, (58, 92, 168), 74)
    poly(d, [(272, 318), (558, 318), (586, 356), (244, 356)], (44, 72, 140))
    star(d, 415, 272, 30)
    # muzzle + giant open grin + tongue
    ell(d, (318, 420, 512, 548), (255, 238, 198), INK, 7)
    ell(d, (382, 432, 448, 472), (52, 34, 30), INK, 5)          # nose
    ell(d, (396, 438, 420, 454), (255, 255, 255), None, 1)
    line(d, [(415, 472), (415, 492)], INK, 7)
    arc(d, (306, 436, 524, 578), 18, 162, INK, 11)              # grin
    rrect(d, (388, 518, 442, 594), 26, (244, 130, 150), INK, 6)  # tongue
    line(d, [(415, 526), (415, 578)], (214, 96, 120), 6)
    # happy closed eyes (arcs) + raised brows
    arc(d, (292, 356, 368, 420), 180, 360, INK, 11)
    arc(d, (462, 356, 538, 420), 180, 360, INK, 11)
    # blush + freckles
    ell(d, (272, 452, 336, 492), (250, 170, 140), None, 1)
    ell(d, (494, 452, 558, 492), (250, 170, 140), None, 1)
    # collar + whistle (guard gear, unused)
    arc(d, (300, 520, 530, 640), 20, 160, (224, 92, 92), 26)
    circle(d, 415, 606, 24, (255, 201, 60), INK, 5)
    star(d, 415, 606, 15, (255, 240, 180))
    # hearts of pure friendliness
    heart(d, 176, 420, 26)
    heart(d, 648, 238, 22)
    heart(d, 232, 612, 18, (250, 160, 180))

    # --- raccoon on the paws, cheeks stuffed, smug ---
    GREY = (150, 152, 160)
    GREY_D = (104, 106, 118)
    # striped tail curling right
    arc(d, (700, 280, 920, 500), -30, 120, INK, 56)
    arc(d, (700, 280, 920, 500), -30, 120, GREY, 44)
    for ang in (0, 38, 76, 110):
        arc(d, (700, 280, 920, 500), ang, ang + 14, GREY_D, 44)
    # sack of loot on its back
    ell(d, (764, 196, 884, 330), (170, 128, 84), INK, 7)
    cookie(d, 806, 214, 26, 0.3)
    cookie(d, 852, 202, 22, 0.9)
    poly(d, [(800, 196), (848, 196), (824, 158)], (170, 128, 84))
    # body leaning toward jar
    ell(d, (628, 268, 806, 452), GREY, INK, 8)
    ell(d, (668, 330, 772, 440), (228, 228, 232), None, 1)
    # little legs dangling onto paws
    ell(d, (620, 420, 684, 478), GREY_D, INK, 6)
    ell(d, (696, 438, 762, 494), GREY_D, INK, 6)
    # arm reaching into jar, arm hugging cookies
    line(d, [(772, 330), (846, 392)], INK, 44)
    line(d, [(772, 330), (846, 392)], GREY, 34)
    circle(d, 852, 396, 24, GREY_D, INK, 6)
    line(d, [(660, 356), (612, 420)], INK, 42)
    line(d, [(660, 356), (612, 420)], GREY, 32)
    cookie(d, 600, 438, 30, 0.5)
    cookie(d, 640, 462, 24, 1.0)
    # head with mask, stuffed cheeks, smug grin
    poly(d, [(640, 196), (668, 132), (706, 182)], GREY)   # ears
    poly(d, [(756, 182), (794, 132), (822, 196)], GREY)
    poly(d, [(656, 186), (672, 152), (694, 180)], (250, 190, 200), None)
    poly(d, [(768, 180), (790, 152), (806, 186)], (250, 190, 200), None)
    circle(d, 731, 248, 92, GREY, INK, 8)
    ell(d, (646, 206, 816, 286), (52, 50, 60), None, 1)   # mask band
    ell(d, (672, 272, 790, 338), (240, 240, 244), INK, 6)  # muzzle/cheeks
    ell(d, (640, 268, 706, 330), (240, 240, 244), None, 1)  # stuffed cheek L
    ell(d, (756, 268, 822, 330), (240, 240, 244), None, 1)  # stuffed cheek R
    circle(d, 694, 244, 17, (255, 255, 255), None, 1)
    circle(d, 768, 244, 17, (255, 255, 255), None, 1)
    circle(d, 700, 248, 8, INK, None, 1)   # eyes glancing at jar
    circle(d, 774, 248, 8, INK, None, 1)
    d.rectangle(box(674, 222, 714, 240), fill=(52, 50, 60))
    d.rectangle(box(748, 222, 788, 240), fill=(52, 50, 60))
    arc(d, (656, 214, 706, 252), 180, 330, (255, 255, 255), 6)  # smug brows
    arc(d, (756, 214, 806, 252), 210, 360, (255, 255, 255), 6)
    ell(d, (712, 282, 750, 308), (52, 34, 30), INK, 4)   # nose
    arc(d, (684, 292, 778, 348), 20, 160, INK, 8)        # grin
    cookie(d, 731, 336, 20, 0.2)                          # cookie in mouth

    # falling cookies + crumbs trail to floor
    cookie(d, 700, 560, 24, 0.7)
    cookie(d, 828, 640, 20, 0.1)
    cookie(d, 606, 700, 18, 1.2)
    for x, y, r in [(660, 640, 7), (760, 730, 6), (560, 800, 7), (880, 760, 6), (480, 880, 6)]:
        circle(d, x, y, r, (200, 140, 80), None, 1)
    # sparkle stars around jar
    star(d, 620, 180, 16, (255, 224, 130))
    star(d, 930, 330, 14, (255, 224, 130))

    img = img.resize((1024, 1024), Image.LANCZOS)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    img.save(path, optimize=True)
    print(path, img.size, os.path.getsize(path))


if __name__ == "__main__":
    main()
