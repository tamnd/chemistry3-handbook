"""E4, Chapter 12: the figures of the opening and of the first section, on how many times an ore is richer."""

import math
import random

from _e4_01 import (
    BACK,
    FILL,
    GREY,
    LINE,
    MAIN,
    MARK,
    WRONG,
    arrow,
    blob,
    card,
    left,
    page,
    rect,
    says,
    tint,
    words,
)
from _e4_04 import table
from _e4_vei import (
    BRINE,
    COPPER,
    DARK,
    GOLDEN,
    NINE,
    QUARTZ,
    STONE,
    WITH,
    crack,
    dots,
    patch,
    spread,
)
from chb.figlib import FULL, figure


# ------------------------------------------------------------------------------------------ the opening
def lorry(c, x, y, s=1.0):
    """A small lorry with rock, its lower left corner at (x, y), 0.86 s long."""
    c.polygon([(x, y + 0.13 * s), (x + 0.58 * s, y + 0.13 * s), (x + 0.62 * s, y + 0.36 * s), (x - 0.02 * s, y + 0.36 * s)], fill=tint(BRINE, 0.35), color=BRINE, width=0.6, layer=MAIN)
    c.polygon([(x + 0.02 * s, y + 0.36 * s), (x + 0.16 * s, y + 0.46 * s), (x + 0.3 * s, y + 0.5 * s), (x + 0.46 * s, y + 0.45 * s), (x + 0.58 * s, y + 0.36 * s)],
              fill=tint(STONE, 0.3), color=STONE, width=0.6, layer=FILL)
    c.polygon([(x + 0.65 * s, y + 0.13 * s), (x + 0.86 * s, y + 0.13 * s), (x + 0.86 * s, y + 0.28 * s), (x + 0.79 * s, y + 0.4 * s), (x + 0.65 * s, y + 0.4 * s)],
              fill=tint(BRINE, 0.7), color=BRINE, width=0.6, layer=MAIN)
    for dx in (0.12, 0.3, 0.74):
        c.circle((x + dx * s, y + 0.1 * s), 0.075 * s, fill=DARK, color=DARK, width=0.3, layer=MARK)


def oval(x, y, rx, ry, n=72):
    return [(x + rx * math.cos(2 * math.pi * i / n), y + ry * math.sin(2 * math.pi * i / n)) for i in range(n)]


def block(c, x, y, a, dx, dy, colour, share=0.6):
    """A block seen a little from above: its front has the side a."""
    c.polygon([(x, y), (x + a, y), (x + a, y + a), (x, y + a)], fill=tint(colour, share + 0.18), color=colour, width=1.0, layer=FILL)
    c.polygon([(x, y + a), (x + a, y + a), (x + a + dx, y + a + dy), (x + dx, y + a + dy)], fill=tint(colour, share + 0.28), color=colour, width=1.0, layer=FILL)
    c.polygon([(x + a, y), (x + a + dx, y + dy), (x + a + dx, y + a + dy), (x + a, y + a)], fill=tint(colour, share), color=colour, width=1.0, layer=FILL)


@figure("e4-12-opening-forty-lorries", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="Left, forty small lorries in five rows, with 1000 t of average crust. In the middle a gold ring of 4 g. Right, one block of white quartz with yellow grains, 60 cm long, with a mass of 0.6 t. Both hold the gold of the ring.")
def opening(c):
    """E4, Chapter 12, fig:vei-opening."""
    page(c, FULL, 3.0)
    for i in range(40):
        lorry(c, 0.2 + 0.86 * (i % 8), 5.75 - 0.87 * (i // 8), 0.86)
    words(c, 3.55, 6.85, "average crust")
    words(c, 3.55, 1.5, ["40 lorries with 25 t each", "1000 t"])
    x, y = 8.55, 4.35
    c.path(oval(x, y, 0.62, 0.7), closed=True, color="#8A6A08", width=1.0, fill="#E2B93B", layer=FILL)
    c.path(oval(x + 0.05, y + 0.02, 0.46, 0.53), closed=True, color="#8A6A08", width=0.8, fill="#ffffff", layer=FILL)
    words(c, x, 5.55, ["ring,", "4 g of gold"])
    words(c, 7.55, y, "=")
    words(c, 9.6, y, "=")
    side = (0.6 / 2.65) ** (1 / 3)
    if not 0.58 < side < 0.62:
        raise ValueError(side)
    bx, by, a = 10.35, 3.1, 1.9
    block(c, bx, by, a, 0.62, 0.5, QUARTZ, 0.62)
    dots(c, [(bx + 0.15 + (a - 0.3) * u, by + 0.15 + (a - 0.3) * v) for u, v in spread(15)], "#C9980A", 0.045)
    words(c, 11.65, 6.85, "ore from a vein")
    c.path([(bx, by - 0.28), (bx + a, by - 0.28)], arrow="<->", color=LINE, width=1.0)
    words(c, bx + a / 2, by - 0.6, "60 cm")
    words(c, 11.65, 1.28, "one block, 0.6 t")
    says(c, 13.35, 0.4, "computed; lorries, ring and block are not to one scale")


# ------------------------------------------------------------------------------------------ three views
def ion(c, x, y, r, colour, letters, share=0.55):
    c.circle((x, y), r, fill=tint(colour, share), color=colour, width=1.0, layer=MARK)
    words(c, x, y, letters)


@figure("e4-12-three-views-a-vein", size=(FULL, 2.75), aspect="auto", kind="three-views",
        alt="Three panels. What you see: a white vein with yellow grains in a grey rock. What the atoms do: above, a copper ion between two chlorides in a straight line; an arrow; below, the copper with four sulfurs around it. What we write: four copper chloride complexes, four iron ions, eight hydrogen sulfides and one oxygen give four chalcopyrite, eight chloride, twelve hydrogen ions and two water.")
def three(c):
    """E4, Chapter 12, fig:vei-three-views."""
    page(c, FULL, 2.75)
    for i, t in enumerate(("what you see", "what the atoms do", "what we write")):
        card(c, 0.1 + 4.5 * i, 0.95, 4.35 + 4.5 * i, 6.85, t, share=0.965)
    rng = random.Random(8)
    rect(c, 0.4, 1.95, 4.05, 6.05, colour=STONE, width=0.8, fill=tint(STONE, 0.45), layer=BACK)
    for _ in range(130):
        x, y = rng.uniform(0.5, 3.95), rng.uniform(2.05, 5.95)
        c.circle((x, y), rng.uniform(0.02, 0.05), fill=tint(DARK, rng.uniform(0.1, 0.6)), color=None, width=0, layer=BACK)
    a, b = crack((1.25, 1.95), (2.35, 6.05), 0.1), crack((2.35, 1.95), (3.3, 6.05), 0.1, phase=1.6)
    c.path([*a, *reversed(b)], closed=True, color=QUARTZ, width=0.9, fill="#F7F7F9", layer=FILL)
    for k in range(17):
        t = (k * 0.618 + 0.2) % 1
        i = int(1 + 22 * ((k * 0.7549) % 1))
        x, y = a[i][0] + (0.15 + 0.7 * t) * (b[i][0] - a[i][0]), a[i][1]
        c.polygon(blob(x, y, 0.1 + 0.05 * rng.random(), 0.08 + 0.05 * rng.random(), rng, 0.2), fill=tint(GOLDEN, 0.2), color=GOLDEN, width=0.6, layer=MAIN)
    words(c, 2.2, 1.4, "white quartz, yellow grains")
    x, y = 6.72, 5.35
    for s in (-1, 1):
        c.segment((x, y), (x + 1.02 * s, y), color=LINE, width=1.6, layer=MAIN)
        ion(c, x + 1.02 * s, y, 0.4, "#2E7D32", "Cl")
    ion(c, x, y, 0.3, COPPER, "Cu")
    arrow(c, (x, 4.75), (x, 4.2), width=1.8)
    y = 2.95
    for dx, dy in ((-0.85, 0.5), (0.85, 0.5), (-0.75, -0.6), (0.75, -0.6)):
        c.segment((x, y), (x + dx, y + dy), color=LINE, width=1.6, layer=MAIN)
        ion(c, x + dx, y + dy, 0.36, GOLDEN, "S")
    ion(c, x, y, 0.3, COPPER, "Cu")
    words(c, x, 1.4, "chloride goes, sulfur comes")
    x = 11.22
    for k, t in enumerate((r"$\mathrm{4\,CuCl_2^- + 4\,Fe^{2+}}$", r"$\mathrm{+\ 8\,H_2S + O_2}$")):
        words(c, x, 5.75 - 0.55 * k, t)
    arrow(c, (x, 4.75), (x, 4.1), width=1.8)
    for k, t in enumerate((r"$\mathrm{4\,CuFeS_2 + 8\,Cl^-}$", r"$\mathrm{+\ 12\,H^+ + 2\,H_2O}$")):
        words(c, x, 3.65 - 0.55 * k, t)
    words(c, x, 1.4, "copper falls")
    says(c, 13.35, 0.45, "drawn, not to scale")


# ------------------------------------------------------------------------------------------ take, wander, drop
def field(c, x0, y0, w, h, rock, way, place):
    """The same 48 atoms: so many in the rock, so many in the stream, so many in one place."""
    if rock + way + place != 48:
        raise ValueError((rock, way, place))
    low = 1.75
    rect(c, x0, y0, x0 + w, y0 + low, colour=STONE, width=0.8, fill=tint(STONE, 0.72), layer=BACK)
    rect(c, x0, y0 + low, x0 + w, y0 + h, colour=STONE, width=0.8, fill=tint(STONE, 0.86), layer=BACK)
    mid = x0 + w / 2
    c.path([(x0 + 0.35, y0 + 0.3), (mid - 0.35, y0 + 0.95), (mid - 0.24, y0 + low + 0.2), (mid - 0.2, y0 + h), (mid + 0.2, y0 + h), (mid + 0.24, y0 + low + 0.2), (mid + 0.35, y0 + 0.95), (x0 + w - 0.35, y0 + 0.3), (mid, y0 + 0.62)],
           closed=True, color=None, width=0, fill=tint(BRINE, 0.72 if way or place else 0.9), layer=FILL)
    places = [(x0 + 0.13 + (w - 0.26) * u, y0 + 0.12 + (low - 0.24) * v) for u, v in spread(48)]
    keep = places if rock == 48 else [places[6 * i] for i in range(rock)]
    dots(c, keep, COPPER, 0.062)
    if way:
        dots(c, [(mid + (-0.09 if i % 2 else 0.09) + 0.02 * math.sin(3.0 * i), y0 + 0.72 + (h - 0.9) * i / (way - 1)) for i in range(way)], COPPER, 0.062)
    if place:
        out, k = [], 0
        for r in range(9):
            n = 1 if r == 0 else 6 * r
            for j in range(n):
                if k < place:
                    t = 2 * math.pi * j / n + 0.2 * r
                    out.append((mid + 0.145 * r * math.cos(t), y0 + h - 0.95 + 0.145 * r * math.sin(t)))
                    k += 1
        dots(c, out, COPPER, 0.062)


@figure("e4-12-take-wander-drop", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="Three pictures of the same rock with 48 dots of metal in each. Take: all 48 dots are spread in the rock at the bottom, and a pale stream runs through it. Wander: 8 dots are still in the rock and 40 are in the stream that rises. Drop: 8 dots are in the rock and 40 lie close together in one place above.")
def take(c):
    """E4, Chapter 12, fig:vei-take."""
    page(c, FULL, 2.75)
    steps = (("take", (48, 0, 0)), ("wander", (8, 40, 0)), ("drop", (8, 0, 40)))
    for k, (name, n) in enumerate(steps):
        x0 = 0.1 + 4.6 * k
        words(c, x0 + 2.05, 6.65, f"{k + 1}. {name}")
        field(c, x0, 1.95, 4.1, 4.3, *n)
        words(c, x0 + 2.05, 1.4, ("48 in the rock", "8 in the rock, 40 on the way", "8 in the rock, 40 in one place")[k])
        if k < 2:
            arrow(c, (x0 + 4.14, 4.1), (x0 + 4.56, 4.1), width=1.6)
    says(c, 13.35, 0.45, "invented numbers; each dot is the same amount of metal")


# ------------------------------------------------------------------------------------------ nine ores
@figure("e4-12-times-the-crust", size=(FULL, 3.3), aspect="auto", kind="graph",
        alt="Nine bars on a scale in powers of ten from 1 to 100,000 times the crust. Iron 9, copper 80, zinc 400, gold in limestone 650, lead 1700, gold in veins 1700, tungsten 3500, tin 6400, mercury 44,000. Copper, zinc, lead and mercury are with sulfur, iron, tungsten and tin with oxygen, and gold is a metal.")
def times(c):
    """E4, Chapter 12, fig:vei-times."""
    page(c, FULL, 3.3)
    x0, x1, y0, step = 3.1, 12.2, 1.55, 0.62
    said = ("9", "80", "400", "650", "1700", "1700", "3500", "6400", "44,000")

    def at(f):
        return x0 + (x1 - x0) * math.log10(f) / 5

    top = y0 + 9 * step + 0.1
    for k in range(6):
        c.segment((at(10**k), y0), (at(10**k), top), color="ink" if k == 0 else "light", width=1.0 if k == 0 else 0.6, layer=BACK)
        words(c, at(10**k), y0 - 0.32, ("1", "10", "100", "1000", "10,000", "100,000")[k])
    for i, (name, _, f, _, w) in enumerate(NINE):
        y = y0 + step * (8.55 - i)
        colour = WITH[w]
        rect(c, x0, y - 0.18, at(f), y + 0.18, colour=colour, width=0.7, fill=tint(colour, 0.45), layer=MAIN)
        words(c, x0 - 0.1, y, name, pos="left", gap=0)
        rect(c, at(f) + 0.06, y - 0.2, at(f) + 0.24 + 0.17 * len(said[i]), y + 0.2, colour=None, width=0, fill="#ffffff", layer=FILL)
        left(c, at(f) + 0.12, y, said[i])
        if abs(float(said[i].replace(",", "")) / f - 1) > 0.025:
            raise ValueError((name, f))
    words(c, (x0 + x1) / 2, y0 - 0.82, "times the share in the crust", colour="mutedtext")
    for x, w, t in ((6.9, "sulfur", "with sulfur"), (9.4, "oxygen", "with oxygen"), (12.0, "metal", "metal")):
        patch(c, x, top + 0.42, WITH[w], t, 0.45)
    says(c, 13.35, 0.3, "computed from data/E4/ore-grades")


# ------------------------------------------------------------------------------------------ ore is also a price
@figure("e4-12-ore-is-also-a-price", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Two graphs of the same hill-shaped curve, the grade along a cut through a rock. Left, the lowest grade that pays is a high line, and only a narrow part of the rock above it is ore. Right, the line is lower, and the part that is ore is almost twice as wide.")
def price(c):
    """E4, Chapter 12, fig:vei-price."""
    page(c, FULL, 2.7)

    def grade(u):
        return 0.14 + 0.79 * math.exp(-(((u - 0.52) / 0.17) ** 2)) + 0.1 * math.exp(-(((u - 0.18) / 0.08) ** 2))

    for x0, line, head in ((0.75, 0.66, "copper is cheap"), (7.35, 0.32, "copper is dear")):
        y0, w, h = 1.6, 5.6, 4.0

        def at(u, v, x0=x0, y0=y0, w=w, h=h):
            return x0 + w * u, y0 + h * v

        us = [i / 400 for i in range(401)]
        c.path([at(0, 0), *[at(u, grade(u)) for u in us], at(1, 0)], closed=True, color=None, width=0, fill=tint(STONE, 0.75), layer=BACK)
        ore = [u for u in us if grade(u) >= line]
        c.path([at(ore[0], 0), *[at(u, grade(u)) for u in ore], at(ore[-1], 0)], closed=True, color=None, width=0, fill=tint(COPPER, 0.4), layer=BACK)
        c.path([at(u, grade(u)) for u in us], color=LINE, width=1.8, layer=MAIN)
        c.segment(at(0, line), at(1, line), color=WRONG, width=1.6, dash="dashed", layer=MARK)
        left(c, x0 + 0.1, y0 + h * line + 0.27, "pays above", colour=WRONG)
        words(c, *at((ore[0] + ore[-1]) / 2, 0.12), "ore")
        words(c, *at(0.88, 0.06), "waste")
        c.path([at(0, 0), (x0 + w + 0.25, y0)], arrow="->", width=1.0)
        c.path([at(0, 0), (x0, y0 + h + 0.35)], arrow="->", width=1.0)
        words(c, x0 + w / 2, 6.35, head)
        words(c, x0 + w / 2, y0 - 0.4, "way through the rock", colour="mutedtext")
        left(c, x0 - 0.55, y0 + h + 0.62, "grade", colour="mutedtext")
    says(c, 13.35, 0.4, "drawn, without numbers")


@figure("e4-12-check-how-many-times", size=(FULL, 1.95), aspect="auto", kind="drawing",
        alt="A table of four invented rocks with grade and share in the crust. A, copper, 1.1 percent, 55 ppm. B, iron, 28 percent, 5.63 percent. C, tin, 0.4 percent, 2 ppm. D, gold, 1.2 ppm, 0.004 ppm.")
def check(c):
    """E4, Chapter 12, fig:vei-check-times."""
    page(c, FULL, 1.95)
    table(c, 0.1, 4.8, (1.3, 3.3, 4.3, 4.3), 0.68, ("rock", "metal", "in the rock", "in the crust"), (
        ("A", "copper", r"1.1 \%", "55 ppm"),
        ("B", "iron", r"28 \%", r"5.63 \%"),
        ("C", "tin", r"0.4 \%", "2 ppm"),
        ("D", "gold", "1.2 ppm", "0.004 ppm"),
    ), (COPPER, WITH["oxygen"], GREY, GOLDEN))
    says(c, 13.35, 0.3, "invented rocks; crust from data/E4/crust-and-chondrite")
