"""E4, Chapter 2: the figures of the section on the trade with sulfur."""

import random

from _e4_01 import (
    BACK,
    FILL,
    IRON,
    LINE,
    MARK,
    PALE,
    ROCK,
    SULFUR,
    left,
    page,
    rect,
    says,
    tint,
    words,
)
from _e4_02 import OXIDE, SULFIDE, price, signed, trade
from chb.figlib import FULL, figure

SEVEN = ("Hg", "Cu", "Pb", "Zn", "Ni", "Mn", "Mg")
NAME = {"Hg": "mercury", "Cu": "copper", "Pb": "lead", "Zn": "zinc", "Ni": "nickel", "Mn": "manganese", "Mg": "magnesium"}
KIND = {"Hg": "soft", "Cu": "soft", "Pb": "middle", "Zn": "middle", "Ni": "middle", "Mn": "hard", "Mg": "hard"}      # the classes of I2, Chapter 9


@figure("e4-02-trade-with-sulfur", size=(FULL, 2.95), aspect="auto", kind="graph",
        alt="Seven bars around zero, in kilojoules for one mole. To the left, to the sulfur: mercury minus 125.8, copper minus 85.0, lead minus 51.5, zinc minus 22.8, nickel minus 20.8. Manganese is a mark at plus 0.6. To the right, stays with oxygen: magnesium plus 84.3.")
def trades(c):
    """E4, Chapter 2, fig:gds-trades."""
    page(c, FULL, 2.95)
    zero, unit, y0, y1 = 8.2, 0.0405, 1.35, 6.15

    def x(v):
        return zero + v * unit

    rect(c, x(-140), y0, zero, y1, colour=None, width=0, fill=tint(SULFUR, 0.9), layer=BACK)
    rect(c, zero, y0, x(110), y1, colour=None, width=0, fill=tint(ROCK, 0.9), layer=BACK)
    words(c, x(-70), 6.55, "to the sulfur", colour=SULFUR)
    words(c, x(55), 6.55, "stays with oxygen", colour=ROCK)
    for v in range(-100, 101, 50):
        c.segment((x(v), y0 - 0.1), (x(v), y0), width=0.8)
        words(c, x(v), y0 - 0.35, signed(v))
    c.segment((x(-140), y0), (x(110), y0), width=1.0)
    for i, m in enumerate(SEVEN):
        y, v = 5.8 - 0.68 * i, trade(m)
        left(c, 0.1, y, NAME[m])
        if abs(v) < 2:
            rect(c, x(v) - 0.06, y - 0.2, x(v) + 0.06, y + 0.2, colour=LINE, width=0.8, fill=LINE, layer=MARK)
            left(c, x(v) + 0.2, y, signed(v, 1))
            continue
        colour = SULFUR if v < 0 else ROCK
        rect(c, x(min(v, 0)), y - 0.2, x(max(v, 0)), y + 0.2, colour=colour, width=0.9, fill=tint(colour, 0.45), layer=FILL)
        if v < 0:
            left(c, zero + 0.2, y, signed(v, 1))
        else:
            c.text((zero - 0.2, y), r"\strut " + signed(v, 1), pos="left", gap=0)
    c.segment((zero, y0), (zero, y1), width=1.2)
    left(c, 0.1, 0.35, "in kJ/mol at 25 °C", colour="mutedtext")
    says(c, 13.35, 0.35, "computed")


@figure("e4-02-soft-meets-soft", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="A scale from 0 to 240 kilojoules, what a metal loses by the trade. Mercury 17.8 and copper 58.6, soft; lead 92.1, zinc 120.8 and nickel 122.8, middle; iron is the border at 143.6; manganese 144.2 and magnesium 227.9, hard. Soft ions have a wide pale cloud, hard ones a small sharp one.")
def soft(c):
    """E4, Chapter 2, fig:gds-soft."""
    page(c, FULL, 2.6)
    x0, unit, y0 = 0.75, 12.2 / 240, 3.55

    def x(v):
        return x0 + v * unit

    border = price("Fe")
    rect(c, x(0), y0, x(border), y0 + 1.5, colour=None, width=0, fill=tint(SULFUR, 0.88), layer=BACK)
    rect(c, x(border), y0, x(240), y0 + 1.5, colour=None, width=0, fill=tint(ROCK, 0.88), layer=BACK)
    words(c, x(48), y0 + 1.75, "makes the trade", colour=SULFUR)
    words(c, x(200), y0 + 1.75, "keeps the oxygen", colour=ROCK)
    c.segment((x(border), y0 - 0.15), (x(border), y0 + 2.1), color=IRON, width=2.0)
    words(c, x(border), y0 + 2.4, "iron, 143.6", colour=IRON)
    c.segment((x(0), y0), (x(240), y0), width=1.0)
    for v in range(0, 241, 40):
        c.segment((x(v), y0 - 0.1), (x(v), y0), width=0.8)
        words(c, x(v), y0 - 0.38, str(v))
    words(c, x(120), y0 - 0.85, "what the metal loses by the trade, in kJ/mol", colour="mutedtext")
    for m in SEVEN:
        p, up = x(price(m)), {"Zn": 0.95, "Ni": 0.35, "Mn": 0.65}.get(m, 0.65)
        rect(c, p - 0.08, y0 - 0.08, p + 0.08, y0 + 0.08, colour="ink", width=0.6, fill="ink", layer=MARK)
        if m in ("Zn", "Ni"):
            c.text((p - 0.15, y0 + up), rf"\strut {m}, {price(m):.1f}", pos="left", gap=0)
        elif m == "Mn":
            left(c, p + 0.15, y0 + up, f"{m}, {price(m):.1f}")
        else:
            words(c, min(p, 12.2), y0 + up, f"{m}, {price(m):.1f}")
    for k, at, r, sharp in (("soft", 1.9, 0.62, False), ("middle", 5.6, 0.45, False), ("hard", 9.6, 0.27, True)):
        ions = ", ".join(m for m in SEVEN if KIND[m] == k)
        for i in range(1 if sharp else 5):
            s = r * (1 - 0.14 * i)
            c.circle((at, 1.3), s, fill=tint(IRON, 0.45 if sharp else 0.9 - 0.08 * i), color=IRON if sharp else tint(IRON, 0.6), width=1.4 if sharp else 0.4, layer=FILL)
        left(c, at + r + 0.2, 1.3, [k, ions])
    says(c, 13.35, 0.35, "computed; the clouds are drawn")


def cube(c, x, y, a, faces):
    """A cube seen from the side and a little from above."""
    d = 0.42 * a
    for pts, colour in (([(x, y), (x + a, y), (x + a, y + a), (x, y + a)], faces[0]), ([(x, y + a), (x + a, y + a), (x + a + d, y + a + d), (x + d, y + a + d)], faces[1]),
                        ([(x + a, y), (x + a + d, y + d), (x + a + d, y + a + d), (x + a, y + a)], faces[2])):
        c.polygon(pts, fill=colour, color="#3B4048", width=0.9, layer=FILL)


def grains(c, x, y, colours, edge, seed):
    """A piece with flat faces, cut from a grid of moved points."""
    rng = random.Random(seed)
    n, m, s = 5, 4, 0.56
    pts = {(i, j): (x + (i - n / 2) * s + rng.uniform(-0.14, 0.14), y + (j - m / 2) * s + rng.uniform(-0.12, 0.12)) for i in range(n + 1) for j in range(m + 1)}
    for i in range(n):
        for j in range(m):
            if (i in (0, n - 1)) and (j in (0, m - 1)):
                continue
            a, b, d, e = pts[i, j], pts[i + 1, j], pts[i + 1, j + 1], pts[i, j + 1]
            for tri in ((a, b, d), (a, d, e)):
                shade = rng.choice(colours)
                c.polygon(tri, fill=shade, color=edge, width=0.5, layer=FILL)


@figure("e4-02-lead-zinc-copper-minerals", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="Three drawn minerals behind the glass of a showcase: galena, PbS, as grey cubes; sphalerite, ZnS, brown; chalcopyrite, CuFeS2, yellow like brass. A label says: look, do not touch.")
def minerals(c):
    """E4, Chapter 2, fig:gds-minerals."""
    page(c, FULL, 2.3)
    rect(c, 0.3, 1.95, 13.15, 5.55, colour=LINE, width=1.8, fill="#F3F7FB", layer=BACK)
    rect(c, 0.1, 1.7, 13.35, 1.95, colour="#7A5230", width=0.8, fill="#B98A5A", layer=BACK)
    for p, q in (((0.7, 4.5), (1.4, 5.3)), ((0.7, 4.0), (1.85, 5.3)), ((12.1, 2.2), (12.8, 3.0))):
        c.segment(p, q, color="#BCD3E6", width=1.4, layer=BACK)
    grey = ("#8D939E", "#C3C8D0", "#6E747F")
    cube(c, 2.45, 2.0, 1.05, grey)
    cube(c, 1.25, 2.0, 0.95, grey)
    cube(c, 1.95, 3.45, 0.62, grey)
    grains(c, 6.75, 3.15, ("#6B3F1D", "#8A5427", "#54300F", "#A06A35"), "#3A2110", 5)
    grains(c, 11.05, 3.15, ("#C9A227", "#DDBB45", "#A98418", "#E8CC6A"), "#6E5410", 9)
    for x, name, what in ((2.35, "galena", "PbS"), (6.75, "sphalerite", "ZnS"), (11.05, "chalcopyrite", "CuFeS$_2$")):
        words(c, x, 1.3, f"{name}, {what}")
    words(c, 6.75, 5.1, "look, do not touch", colour="mutedtext")
    says(c, 13.35, 0.4, "drawn")


@figure("e4-02-check-oxide-or-sulfide", size=(FULL, 2.15), aspect="auto", kind="drawing",
        alt="A table of energies of formation in kilojoules for one mole, oxide and sulfide. A minus 450 and minus 150; B minus 300 and minus 200; C minus 100 and minus 80; D minus 400 and minus 290; iron minus 244.9 and minus 101.3.")
def check_trade(c):
    """E4, Chapter 2, fig:gds-check-trade."""
    page(c, FULL, 2.15)
    rows = [("A", signed(-450), signed(-150)), ("B", signed(-300), signed(-200)), ("C", signed(-100), signed(-80)), ("D", signed(-400), signed(-290)),
            ("iron", signed(OXIDE["Fe0.947O"], 1), signed(SULFIDE["FeS"], 1))]
    for x, t in ((2.6, "metal"), (6.7, "oxide"), (10.7, "sulfide")):
        words(c, x, 5.05, t, colour="mutedtext")
    for i, row in enumerate(rows):
        y = 4.3 - 0.72 * i
        c.segment((1.2, y + 0.37), (12.3, y + 0.37), color=PALE, width=0.8)
        for x, t in zip((2.6, 6.7, 10.7), row, strict=True):
            words(c, x, y, t, colour=IRON if row[0] == "iron" else "ink")
    left(c, 0.1, 0.4, "in kJ/mol at 25 °C", colour="mutedtext")
    says(c, 13.35, 0.4, "invented, but iron is measured")
