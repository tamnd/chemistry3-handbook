"""E4, Chapter 2: the figures of the opening and of the section on the friend."""

import math
import random

from _e4_01 import (
    BACK,
    CRUST,
    FILL,
    GREY,
    IRON,
    LINE,
    MARK,
    MELT,
    PALE,
    SHARE,
    arrow,
    blob,
    card,
    hook,
    iron_of_core,
    lead,
    left,
    mark,
    page,
    rect,
    says,
    tint,
    words,
)
from _e4_02 import (
    CLASS_OF,
    CRUST_PPM,
    FOUR_AND_TWENTY,
    GOLD,
    HUE,
    STONE_PPM,
    WATER,
    factor,
    oval,
)
from chb.figlib import FULL, figure

BRIGHT = "#C9CCD3"


def drop(c, x, y, r, colour=GOLD):
    c.circle((x, y), r, fill=colour, color="#8A6A08", width=0.8 if r > 0.2 else 0.3, layer=MARK)


@figure("e4-02-opening-ring-and-pan", size=(FULL, 2.65), aspect="auto", kind="drawing",
        alt="A gold ring and a pan of 1 kg aluminium on a table. Below, two gold drops with true areas: a large one of 17.7 mg for the material of the Earth and a dot of 0.049 mg for the rocks of the crust.")
def opening(c):
    """E4, Chapter 2, fig:gds-opening."""
    page(c, FULL, 2.65)
    rect(c, 0.1, 4.0, 13.35, 4.25, colour="#7A5230", width=0.8, fill="#B98A5A", layer=FILL)
    # the ring
    x, y = 2.9, 4.85
    c.path(oval(x, y, 0.62, 0.62), closed=True, color="#8A6A08", width=1.0, fill=GOLD, layer=FILL)
    c.path(oval(x + 0.05, y + 0.02, 0.46, 0.48), closed=True, color="#8A6A08", width=0.8, fill="#ffffff", layer=FILL)
    words(c, x, 6.15, "gold ring")
    # the pan
    c.path([(7.2, 5.2), (7.45, 4.4), (7.6, 4.27), (10.2, 4.27), (10.35, 4.4), (10.6, 5.2)], closed=True, color=GREY, width=1.0, fill=BRIGHT, layer=FILL)
    c.path(oval(8.9, 5.2, 1.7, 0.2), closed=True, color=GREY, width=1.0, fill="#E9EBEF", layer=FILL)
    c.path([(10.55, 5.1), (12.6, 5.42), (12.62, 5.25), (10.5, 4.92)], closed=True, color=LINE, width=0.8, fill="#4B5563", layer=FILL)
    words(c, 8.9, 6.15, "pan of aluminium, 1 kg")
    # the gold for 1 kg of aluminium
    whole, crust = (1e6 * t["Au"] / t["Al"] for t in (STONE_PPM, CRUST_PPM))
    assert round(whole, 1) == 17.7 and round(crust, 3) == 0.049 and round(whole / crust) == 364
    big = 1.05
    drop(c, 1.9, 2.45, big)
    left(c, 3.25, 2.65, ["material of the Earth:", "17.7 mg gold", "for 1 kg aluminium"])
    drop(c, 8.35, 2.45, big / math.sqrt(whole / crust))
    left(c, 9.0, 2.65, ["rocks of the crust:", "0.049 mg gold", "for 1 kg aluminium"])
    says(c, 13.35, 0.45, "computed")
    left(c, 0.1, 0.45, "the areas of the drops are to scale", colour="mutedtext")


@figure("e4-02-three-views-iron-takes-nickel", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Three panels. What you see: a cut iron meteorite, bright metal with a dark rim. What the atoms do: rows of iron atoms with a few atoms of nickel between them. What we write: Fe plus NiO gives FeO plus Ni, iron takes the oxygen.")
def three_views(c):
    """E4, Chapter 2, fig:gds-three-views."""
    page(c, FULL, 2.6)
    for i, t in enumerate(("what you see", "what the atoms do", "what we write")):
        card(c, 0.1 + 4.5 * i, 0.95, 4.35 + 4.5 * i, 6.45, t, share=0.965)
    rng = random.Random(4)
    c.polygon(blob(2.2, 3.5, 1.6, 1.75, rng, 0.05), fill="#3C362F", color="#2A2520", width=1.0, layer=BACK)
    face = blob(2.2, 3.5, 1.42, 1.55, random.Random(4), 0.05)
    c.polygon(face, fill="#D5D7DC", color="#8E929B", width=0.8, layer=FILL)
    for k, shade in ((0, "#BFC2C9"), (60, "#EBECEF"), (120, "#B4B8C0")):                       # the bands of the metal
        for s in (-0.9, -0.35, 0.2, 0.75):
            a = math.radians(k + 12)
            ux, uy = math.cos(a), math.sin(a)
            half = 0.82 * math.sqrt(1.4**2 - s * s)
            px, py = 2.2 - s * uy, 3.5 + s * ux
            c.segment((px - half * ux, py - half * uy), (px + half * ux, py + half * uy), color=shade, width=2.4, layer=FILL)
    words(c, 2.2, 1.35, "metal inside, a dark rim")
    # 45 atoms, three of them nickel
    nickel, n = {8, 21, 36}, 0
    for row in range(7):
        for col in range(7 if row % 2 == 0 else 6):
            x, y = 5.1 + 0.55 * col + (0.275 if row % 2 else 0), 2.35 + 0.476 * row
            is_nickel = n in nickel
            colour = MELT if is_nickel else IRON
            c.circle((x, y), 0.265, fill=tint(colour, 0.35 if is_nickel else 0.7), color=colour, width=1.0, layer=FILL)
            n += 1
    assert n == 46 and round(n / len(nickel)) == 15
    c.circle((5.35, 1.42), 0.15, fill=tint(IRON, 0.7), color=IRON, width=1.0, layer=FILL)
    left(c, 5.6, 1.42, "iron")
    c.circle((7.05, 1.42), 0.15, fill=tint(MELT, 0.35), color=MELT, width=1.0, layer=FILL)
    left(c, 7.3, 1.42, "nickel")
    words(c, 11.25, 4.5, r"$\mathrm{Fe + NiO}$")
    arrow(c, (11.25, 4.15), (11.25, 3.4), width=1.6)
    words(c, 11.25, 3.05, r"$\mathrm{FeO + Ni}$")
    words(c, 11.25, 1.35, "iron takes the oxygen")
    says(c, 13.35, 0.45, "drawn, not to scale")


@figure("e4-02-why-a-friend", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="Two glasses of 200 g and 400 g, both with 10 g salt and 10 g sugar. The share of the salt is 5 percent and 2.5 percent. The salt for 1 g of sugar is 1 g in both.")
def friend(c):
    """E4, Chapter 2, fig:gds-friend."""
    page(c, FULL, 2.75)
    for x, mass, high in ((5.8, 200, 1.7), (11.0, 400, 3.4)):
        rect(c, x - 1.1, 2.6, x + 1.1, 2.6 + high, colour=WATER, width=0.4, fill=WATER, layer=BACK)
        c.path([(x - 1.1, 6.35), (x - 1.1, 2.6), (x + 1.1, 2.6), (x + 1.1, 6.35)], color=LINE, width=1.4)
        for dx, colour, t in ((-0.55, GREY, "salt"), (0.55, CRUST, "sugar")):
            rect(c, x + dx - 0.36, 2.66, x + dx + 0.36, 3.2, colour=colour, width=1.0, fill=tint(colour, 0.6), layer=MARK)
            words(c, x + dx, 3.48, t)
        words(c, x, 6.65, f"{mass} g")
    left(c, 0.1, 3.0, ["in each glass:", "10 g salt, 10 g sugar"])
    for y, head, cells in ((1.85, "share of the salt", (r"5 \%", r"2.5 \%")), (1.1, "salt for 1 g of sugar", ("1 g", "1 g"))):
        c.segment((0.1, y + 0.38), (13.35, y + 0.38), color=PALE, width=0.8)
        left(c, 0.1, y, head)
        words(c, 5.8, y, cells[0])
        words(c, 11.0, y, cells[1])
    hook(c, 6.6, 1.1)
    hook(c, 11.8, 1.1)
    says(c, 13.35, 0.4, "computed")


@figure("e4-02-against-aluminium", size=(FULL, 3.6), aspect="auto", kind="graph",
        alt="Enrichment factors of 24 elements in falling order on a scale of powers of ten, from uranium with 34 over aluminium with 1 and iron with 0.031 to gold with 0.0027, nickel with 0.00069 and sulfur with 0.00052.")
def against_aluminium(c):
    """E4, Chapter 2, fig:gds-against-aluminium."""
    page(c, FULL, 3.6)
    x0, x1, y0, unit = 1.45, 13.3, 0.95, 1.2

    def height(f):
        return y0 + unit * (math.log10(f) + 4)

    rect(c, x0, height(0.1), x1, height(2), colour=None, width=0, fill="#EEF0F3", layer=BACK)
    for k in range(-4, 3):
        y = y0 + unit * (k + 4)
        c.segment((x0, y), (x1, y), color="ink" if k == 0 else "light", width=1.1 if k == 0 else 0.6, layer=BACK)
        words(c, x0 - 0.05, y, {-4: "0.0001", -3: "0.001", -2: "0.01", -1: "0.1", 0: "1", 1: "10", 2: "100"}[k], pos="left")
    c.path([(x0, y0), (x0, y0 + 6 * unit + 0.15)], width=1.0)
    left(c, 0.1, y0 + 6 * unit + 0.55, "enrichment factor", colour="mutedtext")
    for x, f, t in ((12.6, 20, "collected"), (2.2, 0.35, "kept"), (2.2, 0.012, "lost")):
        words(c, x, height(f), t, colour="mutedtext")
    left(c, 7.4, height(1) + 0.28, "at 1: kept as well as aluminium")
    step = (x1 - x0 - 0.5) / 23
    for i, e in enumerate(FOUR_AND_TWENTY):
        f, x, k = factor(e), x0 + 0.25 + i * step, CLASS_OF[e]
        y = height(f)
        c.segment((x, height(1)), (x, y), color=tint(HUE[k[0]], 0.5), width=1.0, layer=FILL)
        mark(c, x, y, HUE[k[0]], 0.1)
        words(c, x, y + (0.32 if f > 1.001 else -0.32), e, colour=HUE[k[0]])
    left(c, 1.7, 1.75, "the same colours in all figures:", colour="mutedtext")
    for x, k, t in ((1.7, "R", "rock"), (3.1, "I", "iron"), (4.5, "S", "sulfur")):
        mark(c, x + 0.1, 1.25, HUE[k], 0.1)
        left(c, x + 0.32, 1.25, t)
    says(c, 13.35, 0.4, "computed from data/E4/crust-and-chondrite")


@figure("e4-02-rare-here-common-there", size=(FULL, 2.0), aspect="auto", kind="drawing",
        alt="Three heaps with true areas, the nickel in 1 kg: chondrite 11.2 g, core 58 g, crust 0.075 g. The heap of the crust is hardly visible.")
def rare_here(c):
    """E4, Chapter 2, fig:gds-rare-here."""
    page(c, FULL, 2.0)
    core = iron_of_core(SHARE, 1.87, 0)                # percent; the sum of Chapter 1, with 1.87 percent nickel in the whole Earth and all of it in the core
    grams = {"chondrite": STONE_PPM["Ni"] / 1000, "core": 58.0, "crust": CRUST_PPM["Ni"] / 1000}
    assert round(core, 1) == 5.8
    words(c, 6.7, 4.7, "nickel in 1 kg", colour="mutedtext")
    c.segment((0.3, 1.45), (13.2, 1.45), color=LINE, width=1.0)
    for x, name, t in ((2.2, "chondrite", "11.2 g"), (6.7, "core", "58 g"), (11.3, "crust", "0.075 g")):
        s = math.sqrt(grams[name] / grams["core"])
        c.path([*oval(x, 1.45, 2.3 * s, 2.75 * s, 0, 180), (x - 2.3 * s, 1.45)], closed=True, color=IRON, width=0.9 if s > 0.1 else 0.3, fill=tint(IRON, 0.5), layer=FILL)
        words(c, x, 1.05, f"{name} {t}")
    lead(c, (11.3, 2.1), (11.3, 1.6))
    words(c, 11.3, 2.35, "here it is")
    says(c, 13.35, 0.4, "computed")


@figure("e4-02-check-two-rocks-one-factor", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="Three invented rocks. Fresh rock: 120 ppm nickel, 8.0 percent aluminium. A: 60 ppm and 4.0 percent. B: 60 ppm and 8.0 percent.")
def check_two_rocks(c):
    """E4, Chapter 2, fig:gds-check-two-rocks."""
    page(c, FULL, 2.2)
    places = (4.3, 8.0, 11.7)
    for x, name, colour, seed in zip(places, ("fresh rock", "A", "B"), ("#8A8478", "#B4AC98", "#7F8894"), (3, 8, 12), strict=True):
        words(c, x, 5.25, name)
        c.polygon(blob(x, 3.85, 1.15, 0.75, random.Random(seed), 0.07), fill=colour, color="#4B463E", width=1.0, layer=FILL)
    for y, head, cells in ((2.45, "nickel", ("120 ppm", "60 ppm", "60 ppm")), (1.6, "aluminium", (r"8.0 \%", r"4.0 \%", r"8.0 \%"))):
        c.segment((0.1, y + 0.42), (13.35, y + 0.42), color=PALE, width=0.8)
        left(c, 0.1, y, head)
        for x, t in zip(places, cells, strict=True):
            words(c, x, y, t)
    says(c, 13.35, 0.45, "invented")

