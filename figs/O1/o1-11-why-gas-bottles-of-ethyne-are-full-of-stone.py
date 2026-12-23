"""O1, Chapter 11, fig:cjg-bottle. A steel bottle of ethyne, cut open: a solid full of pores, a liquid in the pores, the gas in the liquid."""

import random

from _o1_11 import page, tint, words

from chb.figlib import FULL, figure

H = 2.6
STONE, WET = "#CFC8BC", "#9CC7DE"


@figure("o1-11-why-gas-bottles-of-ethyne-are-full-of-stone", size=(FULL, H), aspect="auto", kind="drawing",
        alt="On the left a steel bottle that is cut open. It is filled to the top with a grey solid. On the right a round window with a "
            "larger picture of the solid: grains, narrow gaps filled with a blue liquid, and small rods of ethyne in the liquid.")
def bottle(c):
    page(c, FULL, H)
    x, w, y0, y1 = 2.6, 1.05, 0.4, 5.2
    c.path([(x - w, y0), (x + w, y0), (x + w, y1 - 0.8), (x + 0.32, y1 - 0.1), (x + 0.32, y1 + 0.45), (x - 0.32, y1 + 0.45),
            (x - 0.32, y1 - 0.1), (x - w, y1 - 0.8), (x - w, y0)], color="#4B5563", width=3.0)
    c.polygon([(x - w + 0.1, y0 + 0.1), (x + w - 0.1, y0 + 0.1), (x + w - 0.1, y1 - 0.85), (x + 0.24, y1 - 0.2), (x - 0.24, y1 - 0.2),
               (x - w + 0.1, y1 - 0.85)], fill=STONE, color=None)
    pick = random.Random(4)
    for _ in range(170):
        px, py = x + pick.uniform(-0.88, 0.88), pick.uniform(y0 + 0.2, y1 - 0.95)
        c.circle((px, py), 0.028, fill="#8B8375", color=None, n=8)
    cx, cy, r = 7.0, 2.9, 2.1
    c.circle((x + 0.55, 2.6), 0.2, color="ink", width=0.9)
    c.segment((x + 0.62, 2.79), (cx - 1.1, cy + 1.79), color="muted", width=0.7)
    c.segment((x + 0.62, 2.41), (cx - 1.1, cy - 1.79), color="muted", width=0.7)
    c.circle((cx, cy), r, fill=WET, color="ink", width=1.0, n=90)
    grains = []
    for _ in range(6000):
        g = pick.uniform(0.2, 0.55)
        px, py = cx + pick.uniform(-r, r), cy + pick.uniform(-r, r)
        if (px - cx) ** 2 + (py - cy) ** 2 > (r - g - 0.03) ** 2:
            continue
        if all((px - a) ** 2 + (py - b) ** 2 > (g + e + 0.13) ** 2 for a, b, e in grains):
            grains.append((px, py, g))
    for a, b, g in grains:
        c.circle((a, b), g, fill=STONE, color="#8B8375", width=0.8, n=40)
    rods = 0
    for _ in range(4000):
        px, py = cx + pick.uniform(-r, r), cy + pick.uniform(-r, r)
        if (px - cx) ** 2 + (py - cy) ** 2 < (r - 0.25) ** 2 and all((px - a) ** 2 + (py - b) ** 2 > (e + 0.13) ** 2 for a, b, e in grains):
            c.segment((px - 0.09, py), (px + 0.09, py), color="#BE123C", width=2.0)
            rods += 1
            if rods == 26:
                break
    for y, text, colour in ((4.5, "a solid full of pores", "#6B6355"), (3.2, "a liquid in the pores", "#2B6E93"),
                            (1.9, "ethyne, dissolved in it", "#BE123C")):
        c.rounded_rect(9.55, y - 0.12, 9.85, y + 0.12, 0.05, fill=tint(colour, 0.3), color=colour, width=0.8)
        words(c, 10.0, y, text, pos="right")
