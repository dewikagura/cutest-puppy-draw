#!/usr/bin/env python3
"""Draw the Cutest Puppy — make.fun entry.

One original flat-vector illustration of a caramel dachshund puppy, drawn
entirely with Pillow. The puppy sits front-facing: big round head, extra-long
floppy ears framing the face, oversized dark eyes with highlights, cream
muzzle and chest, tiny front paws, a red collar with a gold tag, warm
peach-and-cream palette on a clean background.

Deterministic: fixed coordinates, no randomness, no clock, no network.
Drawn at 2048x2048 and downscaled to 1024x1024 for smooth edges.
"""

import math

from PIL import Image, ImageDraw, ImageFilter

S = 2048  # working canvas size
OUT = "entry.png"

# --- palette (warm, soft, flat) -------------------------------------------
CREAM_BG = (253, 240, 220, 255)      # warm cream background
DISC = (243, 207, 165, 255)          # soft apricot backdrop disc
DISC_RING = (238, 192, 143, 255)     # slightly deeper apricot ring
FUR = (201, 143, 82, 255)            # caramel tan fur
FUR_DARK = (138, 90, 46, 255)        # long floppy ears / shading
FUR_MID = (176, 122, 69, 255)        # inner ear
CREAM_FUR = (247, 227, 195, 255)     # muzzle, chest, paws
DARK = (46, 31, 20, 255)             # eyes, nose
OUTLINE = (122, 78, 38, 255)         # soft outline for head/body
BLUSH = (242, 168, 150, 255)         # cheek blush
TONGUE = (242, 160, 160, 255)        # little tongue
COLLAR = (217, 95, 75, 255)          # red collar
GOLD = (232, 180, 84, 255)           # collar tag
SHADOW = (232, 196, 154, 255)        # ground shadow
SPARKLE = (232, 168, 124, 255)       # sparkle accents
WHITE = (255, 255, 255, 255)


def bezier(p0, p1, p2, p3, n=48):
    """Sample a cubic bezier curve into a list of (x, y) points."""
    pts = []
    for i in range(n + 1):
        t = i / n
        mt = 1 - t
        x = (mt ** 3 * p0[0] + 3 * mt * mt * t * p1[0]
             + 3 * mt * t * t * p2[0] + t ** 3 * p3[0])
        y = (mt ** 3 * p0[1] + 3 * mt * mt * t * p1[1]
             + 3 * mt * t * t * p2[1] + t ** 3 * p3[1])
        pts.append((x, y))
    return pts


def closed_curve(d, outer, inner, fill):
    """Fill a closed shape made of an outer bezier + reversed inner bezier."""
    pts = outer + inner[::-1]
    d.polygon(pts, fill=fill)


def star(d, cx, cy, r, fill):
    """A small four-point sparkle."""
    pts = [(cx, cy - r), (cx + r * 0.28, cy - r * 0.28),
           (cx + r, cy), (cx + r * 0.28, cy + r * 0.28),
           (cx, cy + r), (cx - r * 0.28, cy + r * 0.28),
           (cx - r, cy), (cx - r * 0.28, cy - r * 0.28)]
    d.polygon(pts, fill=fill)


def main():
    img = Image.new("RGBA", (S, S), CREAM_BG)
    d = ImageDraw.Draw(img)

    # --- clean background: soft apricot disc + thin ring ------------------
    d.ellipse([1024 - 780, 1024 - 780, 1024 + 780, 1024 + 780], fill=DISC)
    d.ellipse([1024 - 780, 1024 - 780, 1024 + 780, 1024 + 780],
              outline=DISC_RING, width=14)

    # --- ground shadow (soft, blurred on its own layer) -------------------
    sh = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    ds = ImageDraw.Draw(sh)
    ds.ellipse([640, 1560, 1410, 1680], fill=SHADOW)
    sh = sh.filter(ImageFilter.GaussianBlur(18))
    img.alpha_composite(sh)
    d = ImageDraw.Draw(img)

    # --- ears FIRST (behind head and body): only the crescents outside the
    # silhouettes stay visible, so no thin inner-edge lines show -----------
    # left ear: outer edge top->bottom, inner edge bottom->top
    left_outer = bezier((770, 560), (600, 700), (560, 980), (660, 1180))
    left_inner = bezier((660, 1180), (830, 1020), (880, 800), (900, 640))
    closed_curve(d, left_outer, left_inner, FUR_DARK)
    # left inner ear (tip kept inside the head circle, y < 982 at this x)
    li_outer = bezier((800, 640), (720, 780), (730, 880), (790, 940))
    li_inner = bezier((790, 940), (830, 860), (845, 770), (860, 690))
    closed_curve(d, li_outer, li_inner, FUR_MID)
    # right ear (mirror)
    right_outer = bezier((1278, 560), (1448, 700), (1488, 980), (1388, 1180))
    right_inner = bezier((1388, 1180), (1218, 1020), (1168, 800), (1148, 640))
    closed_curve(d, right_outer, right_inner, FUR_DARK)
    ri_outer = bezier((1248, 640), (1328, 780), (1318, 880), (1258, 940))
    ri_inner = bezier((1258, 940), (1218, 860), (1203, 770), (1188, 690))
    closed_curve(d, ri_outer, ri_inner, FUR_MID)

    # --- tail: small curl peeking out on the right, tip pointing up -------
    tail_pts = bezier((1370, 1470), (1470, 1470), (1545, 1410), (1535, 1325), n=32)
    d.line(tail_pts, fill=FUR_DARK, width=48, joint="curve")
    d.ellipse([1511, 1301, 1559, 1349], fill=FUR_DARK)

    # --- body: sitting, rounded -------------------------------------------
    d.ellipse([660, 1050, 1388, 1660], fill=FUR, outline=OUTLINE, width=10)
    # cream chest patch
    d.ellipse([844, 1180, 1204, 1620], fill=CREAM_FUR)

    # --- collar: red band across the neck + gold tag -----------------------
    d.arc([700, 1000, 1348, 1300], start=15, end=165, fill=COLLAR, width=52)
    d.ellipse([990, 1170, 1058, 1238], fill=GOLD, outline=OUTLINE, width=6)
    d.ellipse([1010, 1190, 1038, 1218], fill=CREAM_BG)

    # --- head: big round head ----------------------------------------------
    d.ellipse([694, 420, 1354, 1080], fill=FUR, outline=OUTLINE, width=10)
    # soft forehead patch
    d.ellipse([924, 470, 1124, 640], fill=(214, 164, 104, 255))

    # --- blush cheeks -------------------------------------------------------
    d.ellipse([700, 880, 810, 990], fill=BLUSH)
    d.ellipse([1238, 880, 1348, 990], fill=BLUSH)

    # --- eyes: oversized, round, glossy ------------------------------------
    for cx in (872, 1176):
        d.ellipse([cx - 82, 660, cx + 82, 824], fill=DARK)
        d.ellipse([cx - 30, 682, cx + 26, 738], fill=WHITE)
        d.ellipse([cx + 34, 762, cx + 58, 786], fill=WHITE)

    # --- muzzle: cream oval -------------------------------------------------
    d.ellipse([834, 830, 1214, 1030], fill=CREAM_FUR)

    # --- nose ----------------------------------------------------------------
    d.ellipse([949, 842, 1099, 942], fill=DARK)
    d.ellipse([972, 856, 1006, 884], fill=WHITE)

    # --- mouth + little tongue ----------------------------------------------
    d.arc([964, 920, 1024, 1000], start=0, end=180, fill=DARK, width=10)
    d.arc([1024, 920, 1084, 1000], start=0, end=180, fill=DARK, width=10)
    d.rounded_rectangle([992, 968, 1056, 1064], radius=30, fill=TONGUE)
    d.line([1024, 990, 1024, 1050], fill=(214, 120, 120, 255), width=6)

    # --- front paws: tiny, cream, with toe lines ----------------------------
    for cx in (872, 1176):
        d.ellipse([cx - 105, 1500, cx + 105, 1640], fill=CREAM_FUR,
                  outline=OUTLINE, width=8)
        d.line([cx - 30, 1560, cx - 30, 1620], fill=OUTLINE, width=6)
        d.line([cx + 30, 1560, cx + 30, 1620], fill=OUTLINE, width=6)

    # --- sparkles around the disc -------------------------------------------
    star(d, 420, 420, 42, SPARKLE)
    star(d, 1620, 500, 34, SPARKLE)
    star(d, 1560, 1560, 30, SPARKLE)
    d.ellipse([480, 1420, 512, 1452], fill=SPARKLE)
    d.ellipse([1500, 700, 1524, 724], fill=SPARKLE)

    # --- downscale for smooth edges, save -----------------------------------
    img = img.convert("RGB").resize((1024, 1024), Image.LANCZOS)
    img.save(OUT, "PNG", optimize=True)


if __name__ == "__main__":
    main()
