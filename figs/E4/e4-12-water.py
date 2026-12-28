"""E4, Chapter 12: the figures of the section on hot salt water."""

import math
import random
from itertools import pairwise

from _e4_01 import (
    BACK,
    FILL,
    GREY,
    LINE,
    MAIN,
    MARK,
    MELT,
    arrow,
    lead,
    left,
    page,
    rect,
    says,
    tint,
    words,
)
from _e4_04 import table
from _e4_vei import BRINE, COPPER, GOLDEN, GRANITE, STONE, crack, spread
from chb.figlib import FULL, figure

CHLORIDE = "#2E7D32"


def together(c, x, y, turn, r=0.16):
    """One copper between two chlorides."""
    for s in (-1, 1):
        c.circle((x + s * 1.75 * r * math.cos(turn), y + s * 1.75 * r * math.sin(turn)), r, fill=tint(CHLORIDE, 0.55), color=CHLORIDE, width=0.8, layer=MARK)
    c.circle((x, y), 0.75 * r, fill=COPPER, color=COPPER, width=0.5, layer=MARK)


@figure("e4-12-copper-in-company", size=(FULL, 2.8), aspect="auto", kind="particles",
        alt="Two boxes of water on a wall of copper sulfide. Left, plain water with only one single copper ion, and the wall is whole. Right, hot brine with fourteen copper ions, each in a straight line between two green chlorides, and the wall is eaten away.")
def company(c):
    """E4, Chapter 12, fig:vei-company."""
    page(c, FULL, 2.8)
    for k, head in enumerate(("plain water", "hot brine")):
        x0 = 0.2 + 6.8 * k
        x1 = x0 + 6.3
        words(c, x0 + 3.15, 6.75, head)
        rect(c, x0, 1.85, x1, 6.35, colour=GREY, width=0.9, fill=tint(BRINE if k == 0 else MELT, 0.86), layer=BACK)
        n = 60
        if k == 0:
            top = [(x0 + 6.3 * i / n, 2.85) for i in range(n + 1)]
        else:
            top = [(x0 + 6.3 * i / n, 2.5 - 0.16 * abs(math.sin(5 * math.pi * i / n)) - 0.09 * math.sin(2 * math.pi * i / n)) for i in range(n + 1)]
        c.path([(x0, 1.85), *top, (x1, 1.85)], closed=True, color=GOLDEN, width=1.0, fill=tint(GOLDEN, 0.4), layer=FILL)
        words(c, x0 + 3.15, 2.05 if k else 2.33, "copper sulfide")
    c.circle((3.6, 4.6), 0.12, fill=COPPER, color=COPPER, width=0.5, layer=MARK)
    turn = (0.2, 1.1, 2.4, 0.7, 1.9, 2.9, 1.4, 0.4, 2.2, 1.0, 2.7, 0.1, 1.6, 2.5)
    i = 0
    for row, m in ((5.85, 5), (4.75, 4), (3.65, 5)):
        for j in range(m):
            x = 7.0 + 6.3 * (j + 0.5) / 5 if m == 5 else 7.0 + 6.3 * (j + 1) / 5
            together(c, x, row, turn[i])
            i += 1
    c.circle((1.0, 1.15), 0.12, fill=COPPER, color=COPPER, width=0.5, layer=MARK)
    left(c, 1.3, 1.15, "copper ion")
    c.circle((4.1, 1.15), 0.16, fill=tint(CHLORIDE, 0.55), color=CHLORIDE, width=0.8, layer=MARK)
    left(c, 4.45, 1.15, "chloride ion, bound to copper")
    says(c, 13.35, 0.4, "drawn; the other ions and the water molecules are left out")


@figure("e4-12-porphyry-cut-open", size=(FULL, 3.4), aspect="auto", kind="drawing",
        alt="The ground under an old volcano, cut open. At the bottom lies a wide chamber of granite, above it a finger of frozen melt. Around the top of the finger a net of thin cracks fills the rock, and a brown shell marks the ore there.")
def porphyry(c):
    """E4, Chapter 12, fig:vei-porphyry."""
    page(c, FULL, 3.4)
    top = [(0.3, 6.1), (2.2, 6.4), (3.7, 7.35), (4.4, 7.95), (4.75, 7.8), (5.1, 7.95), (5.8, 7.3), (7.2, 6.45), (9.3, 6.1)]
    c.path([(0.3, 0.95), *top, (9.3, 0.95)], closed=True, color=STONE, width=1.0, fill=tint(STONE, 0.72), layer=BACK)
    chamber = [(4.75 + 3.6 * math.copysign(abs(math.cos(t)) ** 0.7, math.cos(t)), 1.75 + 0.62 * math.copysign(abs(math.sin(t)) ** 0.8, math.sin(t))) for t in (2 * math.pi * i / 90 for i in range(90))]
    c.path(chamber, closed=True, color=GRANITE, width=1.0, fill=tint(GRANITE, 0.45), layer=FILL)
    side = [(4.05, 2.35), (4.25, 2.9), (4.28, 3.9), (4.42, 4.45), (4.75, 4.65), (5.08, 4.45), (5.22, 3.9), (5.25, 2.9), (5.45, 2.35)]
    c.path([(4.05, 2.25), *side, (5.45, 2.25)], closed=True, color=None, width=0, fill=tint(GRANITE, 0.45), layer=FILL)
    c.path(side, color=GRANITE, width=1.0, layer=FILL)

    def shell(f, m=40):
        return [(4.75 + f * 1.75 * math.cos(t), 3.35 + f * 1.95 * math.sin(t)) for t in (math.pi * (-0.06 + 1.12 * i / m) for i in range(m + 1))]

    c.path([*shell(1.12), *reversed(shell(0.66))], closed=True, color=COPPER, width=0.8, fill=tint(COPPER, 0.55), layer=FILL)
    rng = random.Random(11)
    for i, (u, v) in enumerate(spread(130)):
        t = math.pi * (-0.08 + 1.16 * u)
        f = math.sqrt(0.4**2 + (1.45**2 - 0.4**2) * v)
        x, y = 4.75 + f * 1.75 * math.cos(t), 3.35 + f * 1.95 * math.sin(t)
        a = t + (0.45, -0.75, 1.3)[i % 3] + rng.uniform(-0.3, 0.3)
        k = rng.uniform(0.18, 0.27)
        c.path(crack((x - k * math.cos(a), y - k * math.sin(a)), (x + k * math.cos(a), y + k * math.sin(a)), 0.02, n=8), color="#FFFFFF" if f > 0.62 and f < 1.15 else GREY, width=0.9, layer=MAIN)
    for y, x, t in ((7.4, 5.75, "old volcano"), (5.75, 5.7, "net of thin cracks"), (4.4, 6.35, "shell of ore"), (3.0, 5.15, "finger of melt, now frozen"), (1.75, 8.1, "chamber")):
        lead(c, (x, y), (9.55, y))
        left(c, 9.65, y, t)
    says(c, 13.35, 0.4, "drawn, not to scale")


@figure("e4-12-reasons-to-fall", size=(FULL, 2.4), aspect="auto", kind="drawing",
        alt="A table of five reasons to fall, for copper and for gold. It gets colder: plus for both. Another water comes in: plus for both. Sulfur comes in: plus for copper, 0 for gold. The acid goes: plus for copper, 0 for gold. It boils: 0 for copper, plus for gold.")
def reasons(c):
    """E4, Chapter 12, fig:vei-reasons."""
    page(c, FULL, 2.4)
    table(c, 0.1, 5.9, (6.0, 3.6, 3.6), 0.72, ("what happens", "copper", "gold"), (
        ("it gets colder", "+", "+"),
        ("another water comes in", "+", "+"),
        ("sulfur comes in", "+", "0"),
        ("the acid goes", "+", "0"),
        ("it boils", "0", "+"),
    ), (BRINE, BRINE, GOLDEN, GRANITE, MELT))
    says(c, 13.35, 0.35, "drawn; plus: it falls, 0: it does little")


@figure("e4-12-room-for-the-copper", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="A graph without a scale for the amounts. The temperature goes from 700 degrees at the left to 300 at the right. The grey line of quartz falls until 500 degrees, rises between 500 and 350, and falls again. The brown line of copper sulfide is high until about 450 degrees and falls steeply between 425 and 350.")
def room(c):
    """E4, Chapter 12, fig:vei-room."""
    page(c, FULL, 2.8)
    x0, x1, y0, y1 = 1.0, 9.4, 1.65, 6.3

    def at(t, v):
        return x0 + (x1 - x0) * (700 - t) / 400, y0 + (y1 - y0) * v

    rect(c, at(500, 0)[0], y0, at(350, 0)[0], y1, colour=None, width=0, fill=tint(BRINE, 0.86), layer=BACK)
    for t in (700, 600, 500, 400, 300):
        x, _ = at(t, 0)
        c.segment((x, y0 - 0.08), (x, y0), width=0.8)
        words(c, x, y0 - 0.32, str(t))
    c.path([(x0, y0), (x1 + 0.3, y0)], arrow="->", width=1.0)
    c.path([(x0, y0), (x0, y1 + 0.3)], arrow="->", width=1.0)
    words(c, (x0 + x1) / 2, y0 - 0.8, "temperature in °C, cooling to the right", colour="mutedtext")
    left(c, 0.3, y1 + 0.55, "held by the water", colour="mutedtext")

    def smooth(u):
        u = min(1, max(0, u))
        return u * u * (3 - 2 * u)

    def quartz(t):
        if t >= 500:
            return 0.82 - 0.56 * smooth((700 - t) / 200 * 0.5 + 0.0) * 1.0 if t > 700 else 0.82 - 0.54 * math.sin(math.pi / 2 * (700 - t) / 200)
        if t >= 350:
            return 0.28 + 0.2 * smooth((500 - t) / 150)
        return 0.48 - 0.12 * smooth((350 - t) / 80)

    def copper(t):
        return 0.93 - 0.05 * (700 - t) / 275 if t >= 425 else 0.88 - 0.72 * smooth((425 - t) / 75) - 0.05 * max(0, 350 - t) / 50

    for f, colour in ((quartz, GREY), (copper, COPPER)):
        c.path([at(700 - k, f(700 - k)) for k in range(401)], color=colour, width=2.4, layer=MAIN)
    left(c, 9.75, at(300, quartz(300))[1], "quartz", colour=GREY)
    left(c, 9.75, at(300, copper(300))[1], "copper sulfide", colour=COPPER)
    words(c, at(425, 0)[0], y0 + 0.35, "room opens")
    left(c, 9.75, 5.9, ["in the blue part", "quartz dissolves", "again, and copper", "sulfide falls"], colour="mutedtext")
    says(c, 13.35, 0.35, "drawn after words, without a scale")


@figure("e4-12-check-where-does-it-fall", size=(FULL, 3.1), aspect="auto", kind="drawing",
        alt="A long crack from the lower left to the surface at the upper right, with four places. A, 650 degrees, salty and sour, nothing changes. B, a net of cracks, the water cools from 420 to 350 degrees, and copper goes from 2000 to 500 ppm. C, 300 degrees, fresh rock with feldspar takes the acid. D, 180 degrees, near the surface, the water boils.")
def check(c):
    """E4, Chapter 12, fig:vei-check-fall."""
    page(c, FULL, 3.1)
    rect(c, 0.3, 0.95, 13.2, 7.0, colour=None, width=0, fill=tint(STONE, 0.8), layer=BACK)
    c.segment((0.3, 7.0), (13.2, 7.0), color=STONE, width=1.4)
    places = ((1.3, 1.9), (4.6, 3.55), (8.2, 5.0), (11.9, 6.3))
    way = [(0.3, 1.4), *places, (12.6, 7.0)]
    line = []
    for p, q in pairwise(way):
        line += crack(p, q, 0.08)
    c.path([(x, y + 0.13) for x, y in line] + [(x, y - 0.13) for x, y in reversed(line)], closed=True, color=BRINE, width=0.7, fill=tint(BRINE, 0.55), layer=FILL)
    rng = random.Random(4)
    for _ in range(34):
        t, a = rng.uniform(0, 6.28), rng.uniform(0, 3.14)
        r, s = rng.uniform(0.35, 0.95), rng.uniform(0.12, 0.26)
        x, y = places[1][0] + 1.15 * r * math.cos(t), places[1][1] + 0.8 * r * math.sin(t)
        c.segment((x - s * math.cos(a), y - s * math.sin(a)), (x + s * math.cos(a), y + s * math.sin(a)), color=BRINE, width=0.9, layer=MAIN)
    for i in range(7):
        for up in (-1, 1):
            x = 7.3 + 0.3 * i
            y = 5.0 + 0.36 * (x - 8.2) + up * (0.42 + 0.17 * (i % 2))
            c.polygon([(x - 0.13, y - 0.06), (x + 0.1, y - 0.08), (x + 0.13, y + 0.06), (x - 0.1, y + 0.08)], fill=tint(GRANITE, 0.35), color=GRANITE, width=0.6, layer=MAIN)
    for i, (u, v) in enumerate(spread(12)):
        c.circle((11.9 + 0.75 * (u - 0.45), 6.35 + 0.45 * (v - 0.6)), 0.05 + 0.02 * (i % 3), fill="#ffffff", color=BRINE, width=0.7, layer=MARK)
    for name, (x, y) in zip("ABCD", places, strict=True):
        c.circle((x, y), 0.25, fill="#ffffff", color=LINE, width=1.2, layer=MARK)
        words(c, x, y, name)
    for x, y, lines in ((0.6, 3.4, ["650 °C, salty", "and sour,", "nothing changes"]), (5.95, 2.75, ["net of cracks, 420 to 350 °C,", "copper 2000 to 500 ppm"]),
                        (9.2, 4.2, ["300 °C, fresh rock with", "feldspar takes the acid"]), (8.25, 6.4, ["180 °C, near the", "surface, it boils"])):
        left(c, x, y, lines)
    arrow(c, (2.2, 1.5), (3.4, 2.1), colour=BRINE, width=1.6)
    left(c, 3.6, 1.45, "the way of the water")
    says(c, 13.35, 0.4, "invented")
