"""T1, Chapter 5, Section 6. Air past a cold coil: 39 percent goes round it and is mixed in behind it."""

import math

from _t1 import GREY, MASS, WATER, arrow, page, tint, words
from _t1_05 import FILL, pipe

from chb.figlib import FULL, figure

H = 2.8
DAMP, DRY, ROOM = 18.8, 7.6, 12.0
b = (ROOM - DRY) / (DAMP - DRY)
assert round(100 * b) == 39 and abs(b * DAMP + (1 - b) * DRY - ROOM) < 1e-12
PAST = "#B45309"


@figure("t1-05-side-road", size=(FULL, H), kind="drawing",
        alt="Damp air comes from the left with 18.8 grams of water for each kilogram of dry air. At a branch 61 percent goes through a cold coil and leaves it with 7.6 grams, and water drips off the coil. 39 percent goes over the coil on a side road and still has 18.8 grams. Behind the coil both parts meet and go on into the room with 12.0 grams. The bands are as wide as the parts of the air.")
def way(c):
    page(c, FULL, H)
    y, per = 2.9, 1.0
    pipe(c, [(0.3, y), (3.0, y)], 1, per)
    pipe(c, [(10.4, y), (13.1, y)], 1, per)
    pipe(c, [(3.0, y - b / 2), (10.4, y - b / 2)], 1 - b, per)
    up = y + 2.1
    pipe(c, [(3.0 + b / 2, y + 0.5 - b), (3.0 + b / 2, up), (10.4 - b / 2, up), (10.4 - b / 2, y + 0.5 - b)], b, per, colour=PAST)
    c.path([(3.0 - 0.02, y + 0.5 - b), (3.0 + b, y + 0.5 - b), (3.0 + b, y + 0.5), (2.98, y + 0.5)], closed=True, color=None, fill=tint(PAST, 0.55), layer=FILL)
    c.path([(10.42, y + 0.5 - b), (10.4 - b, y + 0.5 - b), (10.4 - b, y + 0.5), (10.42, y + 0.5)], closed=True, color=None, fill=tint(PAST, 0.55), layer=FILL)
    for p, q in (((1.0, y), (2.3, y)), ((11.2, y), (12.6, y))):
        arrow(c, [p, q])
    arrow(c, [(3.7, y - b / 2), (4.7, y - b / 2)])
    arrow(c, [(8.8, y - b / 2), (9.7, y - b / 2)])
    arrow(c, [(6.1, up), (7.3, up)], colour=PAST)
    # the coil
    x0, x1, lo, hi = 5.2, 8.2, y - 0.85, y + 0.75
    c.path([(x0, lo), (x1, lo), (x1, hi), (x0, hi)], closed=True, color=GREY, width=1.2, fill=tint(GREY, 0.92), layer=2)
    c.path([(x0 + 0.3 + 0.025 * k, y - 0.05 + 0.5 * math.sin(k / 96 * 12 * math.pi)) for k in range(97)], color="#1D4ED8", width=2.0)
    words(c, (x0 + x1) / 2, hi + 0.28, "cold coil")
    for k in range(3):
        c.circle((6.0 + 0.7 * k, lo - 0.25 - 0.12 * (k % 2)), 0.07, color=WATER, fill=WATER)
    words(c, 6.7, lo - 0.75, "water drips off", colour=WATER)
    words(c, 1.5, y + 1.65, ["damp air", f"{DAMP}"])
    words(c, 12.0, y + 1.65, ["into the room", f"{ROOM:.1f}"])
    words(c, 9.35, lo - 0.1, f"{DRY}")
    words(c, 6.7, up + 0.55, f"past the coil: {round(100 * b)} percent, still {DAMP}", colour=PAST)
    words(c, 4.15, lo - 0.1, f"{round(100 - 100 * b)} percent", colour=MASS)
    words(c, 6.73, 0.45, "numbers: grams of water for each kilogram of dry air", colour="mutedtext")
