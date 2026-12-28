"""M3, Chapter 8: soft magnets, the cell, the paper lab, the door of a fridge, and the summary."""

import math

from _m3 import CERAMIC, GREY, LINE, PULL, curve, mark, page, panel, plot, rect, says, soft, words
from _m3_08 import DOWN, FERRITE, IRON, NEO, UP, axes, draw_loop, moment, slabs, ways

from chb.figlib import BACK, FILL, FULL, MAIN, MARK, figure, tint

ND = r"Nd\textsubscript{2}Fe\textsubscript{14}B"
RED = "#B91C1C"


@figure("m3-08-loss-in-a-core", size=(FULL, 2.7), kind="graph",
        alt="Two straight lines from zero. For 60 rounds in a second the heat is 15.7 watt at an area of 200 joule for each cubic metre, for 50 rounds it is 13.1. A mark stands at 100 joule for each "
            "cubic metre and 6.5 watt.")
def loss(c):
    page(c, FULL, 2.7)

    def p(a, f):
        return a * 10 / 7650 * f
    assert abs(p(100, 50) - 6.54) < 0.005
    at = plot(c, (1.6, 1.35, 10.4, 5.8), (0, 200), (0, 17), (0, 50, 100, 150, 200), (0, 5, 10, 15), "area of the loop in J/m³", "heat in watt", grid=True)
    curve(c, at, lambda a: p(a, 50), 0, 200, colour=UP, width=2.4)
    curve(c, at, lambda a: p(a, 60), 0, 200, colour=RED, width=2.4, dash="dashed")
    mark(c, *at(100, p(100, 50)), r=0.12)
    words(c, *at(203, p(200, 60)), "60 in a second", pos="right", colour=RED)
    words(c, *at(203, p(200, 50)), "50 in a second", pos="right", colour=UP)
    words(c, *at(104, p(100, 50) - 1.1), "our example, 6.5 W", pos="right")
    says(c, 13.35, 0.4, "computed, a core of 10 kg")


def swirl(c, x, y, a, b, colour=RED, width=1.4):
    """A current that runs round in a flat ring with the half axes a and b."""
    pts = [(x + a * math.copysign(abs(math.cos(t)) ** 0.5, math.cos(t)), y + b * math.copysign(abs(math.sin(t)) ** 0.5, math.sin(t))) for t in (2 * math.pi * k / 96 for k in range(97))]
    c.path(pts, color=colour, width=width)
    i = 4 if a > 0.3 else 2
    c.path([pts[96 - i], pts[3]], arrow="->", color=colour, width=width)


@figure("m3-08-thin-sheets", size=(FULL, 2.4), kind="drawing",
        alt="Left a square block of iron with wide rings of current inside. Right the same square cut into eight thin sheets with a coat between them. Each sheet has only narrow rings.")
def sheets(c):
    page(c, FULL, 2.4)
    y, s = 1.2, 3.8
    x = 1.6
    rect(c, x, y, x + s, y + s, colour=LINE, width=1.5, fill=tint(IRON, 0.75))
    for f in (0.44, 0.31, 0.18):
        swirl(c, x + s / 2, y + s / 2, s * f, s * f, width=2.2 if f > 0.4 else 1.7 if f > 0.3 else 1.2)
    x2, w = 8.0, s / 8
    for i in range(8):
        rect(c, x2 + i * (w + 0.09), y, x2 + i * (w + 0.09) + w, y + s, colour=LINE, width=1.1, fill=tint(IRON, 0.75))
        swirl(c, x2 + i * (w + 0.09) + w / 2, y + s / 2, 0.14, s * 0.45, width=0.9)
    words(c, x + s / 2, y + s + 0.4, "one block")
    words(c, x2 + 2.2, y + s + 0.4, "eight sheets, each with a coat")
    words(c, x + s / 2, 0.75, "wide rings, much heat", colour="mutedtext")
    words(c, x2 + 2.2, 0.75, "narrow rings, little heat", colour="mutedtext")
    says(c, 13.35, 0.25, "drawn")


# The cell of record 1540077 of the Crystallography Open Database: P4(2)/mnm, a = 8.80, c = 12.19, in angstroms.
SITES = (("Nd", 0.266, 0.266, 0.0), ("Nd", 0.139, -0.139, 0.0), ("B", 0.368, -0.368, 0.0), ("Fe", 0.5, 0.5, 0.113), ("Fe", 0.0, 0.5, 0.0), ("Fe", 0.097, 0.097, 0.205),
         ("Fe", 0.318, 0.318, 0.247), ("Fe", 0.224, 0.568, 0.128), ("Fe", 0.039, 0.359, 0.176))


def cell():
    """All atoms of the cell, from the sixteen motions of the group."""
    out = {}
    for s, x, y, z in SITES:
        for p, q, r in ((x, y, z), (-x, -y, z), (0.5 - y, 0.5 + x, z + 0.5), (0.5 + y, 0.5 - x, z + 0.5), (0.5 - x, 0.5 + y, 0.5 - z), (0.5 + x, 0.5 - y, 0.5 - z), (y, x, -z), (-y, -x, -z)):
            for g in (1, -1):
                t = tuple(round((g * v) % 1.0, 4) % 1.0 for v in (p, q, r))
                if not any(k == s and all(min(abs(a - b), 1 - abs(a - b)) < 0.004 for a, b in zip(t, o)) for o, k in out.items()):
                    out[t] = s
    return out


@figure("m3-08-one-easy-axis", size=(FULL, 3.3), kind="crystal",
        alt="The tall cell of the magnet seen from the side, 0.88 nanometres wide and 1.22 high. Large atoms of neodymium lie in two flat layers with the small boron atoms, and many atoms of iron lie "
            "between the layers. An arrow along the tall side is the easy direction.")
def axis(c):
    page(c, FULL, 3.3)
    atoms = cell()
    assert [sum(k == s for k in atoms.values()) for s in ("Nd", "Fe", "B")] == [8, 56, 4]
    k, x0, y0 = 0.5, 3.4, 1.35                          # centimetres for one angstrom
    a, h = 8.80, 12.19
    hue = {"Nd": (NEO, 0.34), "Fe": (IRON, 0.2), "B": (CERAMIC, 0.15)}
    all_ = []
    for (u, v, w), s in atoms.items():
        for du in (0, 1):
            for dw in (0, 1):
                if u + du <= 1.001 and w + dw <= 1.001:
                    all_.append((v, u + du, w + dw, s))
    for v, u, w, s in sorted(all_, reverse=True):
        col, r = hue[s]
        c.circle((x0 + k * a * u, y0 + k * h * w), r, fill=tint(col, 0.25 + 0.5 * v), color=col, width=0.8, layer=MAIN)
    rect(c, x0, y0, x0 + k * a, y0 + k * h, colour=LINE, width=1.6, layer=BACK)
    c.path([(x0 - 0.75, y0 + 1.6), (x0 - 0.75, y0 + k * h - 1.6)], arrow="<->", color=UP, width=3.2)
    words(c, x0 - 1.0, y0 + k * h / 2, ["the easy", "axis,", "1.22 nm"], pos="left", colour=UP)
    words(c, x0 + k * a / 2, y0 - 0.55, "0.88 nm")
    X = 9.0
    for v, s, n in ((6.3, "Nd", "neodymium, 8 atoms"), (5.5, "Fe", "iron, 56 atoms"), (4.7, "B", "boron, 4 atoms")):
        c.circle((X, v), hue[s][1], fill=tint(hue[s][0], 0.4), color=hue[s][0], width=0.8)
        words(c, X + 0.4, v, n, pos="right")
    words(c, X - 0.3, 3.3, ["neodymium in flat layers,", "iron between them"], pos="right", colour="mutedtext")
    says(c, 13.35, 0.4, "measured, atoms drawn small")


START = ("100011", "100100", "011000", "101001", "101111", "011001")      # the net of the lab, made by a program


@figure("m3-08-lab-squares-that-agree", size=(FULL, 3.0), kind="drawing",
        alt="A net of six rows and six columns with eighteen crosses. On the right an example: a square with a cross at the edge of the net has three neighbours, one with a cross and two empty.")
def net(c):
    page(c, FULL, 3.0)
    s, x0, y0 = 0.98, 1.0, 0.75
    assert sum(r.count("1") for r in START) == 18

    def cross(x, y):
        for q in (-1, 1):
            c.segment((x - 0.26, y - 0.26 * q), (x + 0.26, y + 0.26 * q), width=2.2)
    for i in range(6):
        words(c, x0 - 0.35, y0 + s * (5.5 - i), rf"\textbf{{{i + 1}}}", colour=UP)
        words(c, x0 + s * (i + 0.5), y0 + 6 * s + 0.3, rf"\textbf{{{i + 1}}}", colour=UP)
        for j in range(6):
            x, y = x0 + s * j, y0 + s * (5 - i)
            rect(c, x, y, x + s, y + s, colour=LINE, width=0.9, fill="#FFFFFF")
            if START[i][j] == "1":
                cross(x + s / 2, y + s / 2)
    words(c, x0 - 0.1, 0.4, "rows down, columns to the right", pos="right", gap=0, colour="mutedtext")
    X, Y = 10.0, 3.3
    for a, b, on, hot in ((0, 0, 1, 0), (0, 1, 1, 0), (1, 0, 0, 1), (0, -1, 0, 1)):
        x, y = X + s * a, Y + s * b
        rect(c, x, y, x + s, y + s, colour=RED if (a, b) == (0, 0) else LINE, width=2.4 if (a, b) == (0, 0) else 0.9, fill="#FFFFFF" if not hot else tint(CERAMIC, 0.8), layer=MARK if (a, b) == (0, 0) else MAIN)
        if on:
            cross(x + s / 2, y + s / 2)
    c.segment((X, Y - s - 0.3), (X, Y + 2 * s + 0.3), color=GREY, width=1.4, dash="dashed")
    words(c, X - 0.15, Y + s / 2, ["edge", "of the net"], pos="left", colour="mutedtext")
    words(c, X + s + 0.2, Y + 1.55 * s, "like it", pos="right")
    words(c, X + 2 * s + 0.15, Y + s / 2, "not like it", pos="right", colour=CERAMIC)
    words(c, X + s + 0.2, Y - 0.5 * s, "not like it", pos="right", colour=CERAMIC)
    words(c, X + 0.6, 1.5, ["two of three are not like it:", "this square turns"])
    says(c, 13.35, 0.4, "invented by a program")


@figure("m3-08-problem-door-of-a-fridge", size=(FULL, 2.5), kind="drawing",
        alt="A cut through the edge of a fridge door. A soft hose is fixed to the door. In its flat end lies a dark strip of rubber with grains, and it touches the steel sheet of the frame.")
def door(c):
    page(c, FULL, 2.5)
    rect(c, 0.6, 0.9, 1.5, 5.6, colour=LINE, width=1.4, fill="#E8EBF0")
    words(c, 1.05, 5.95, "door")
    hose = [(1.5, 1.7), (2.6, 1.7), (3.2, 2.2), (3.9, 1.7), (4.6, 1.7), (4.6, 4.9), (3.9, 4.9), (3.2, 4.4), (2.6, 4.9), (1.5, 4.9)]
    c.path(soft(hose, closed=True), closed=True, color="#0F766E", width=2.2, fill=tint("#0F766E", 0.92))
    rect(c, 3.95, 2.0, 4.5, 4.6, colour=FERRITE, width=1.4, fill=tint(FERRITE, 0.45), layer=MARK)
    rect(c, 4.72, 0.9, 5.0, 5.6, colour=LINE, width=1.4, fill="#9AA3AF")
    rect(c, 5.0, 0.9, 5.9, 5.6, colour=LINE, width=0.8, fill="#F3F4F6")
    words(c, 5.35, 5.95, "frame")
    for y, w, to in ((5.0, "steel sheet of the frame", (4.86, 5.2)), (4.0, "strip of rubber and ferrite", (4.3, 4.0))):
        c.segment((7.0, y), to, color=GREY, width=0.8, layer=MARK)
        words(c, 7.05, y, w, pos="right")
    words(c, 3.05, 1.3, "hose of soft plastic", colour="#0F6868")
    words(c, 7.05, 2.9, ["the strip is 10 mm wide", "and 2.0 mm thick"], pos="right", colour="mutedtext")
    says(c, 13.35, 0.35, "drawn")


@figure("m3-08-summary-magnets", size=(FULL, 3.6), kind="drawing",
        alt="Four panels. First a net of arrows that all point up. Second a piece with four blocks, up and down in turn. Third a wide and a narrow loop. Fourth a straight line with the "
            "largest box under it.")
def summary(c):
    page(c, FULL, 3.6)
    for i, (t, col) in enumerate((("neighbours agree", UP), ("blocks cancel", CERAMIC), ("a loop remembers", NEO), ("a box does the work", "#0F766E"))):
        x, y = 0.2 + 6.7 * (i % 2), 4.85 - 4.3 * (i // 2)
        panel(c, x, y, x + 6.3, y + 4.1, t, colour=col)
        if i == 0:
            for a in range(6):
                for b in range(3):
                    moment(c, x + 0.9 + 0.9 * a, y + 1.25 + 0.8 * b, 90, 0.6)
            words(c, x + 3.15, y + 0.5, "exchange, short arm")
        if i == 1:
            slabs(c, x + 1.15, y + 0.95, y + 3.2, [1.0] * 4, length=1.3)
            words(c, x + 3.15, y + 0.5, "the field outside, long arm")
        if i == 2:
            at = axes(c, (x + 0.8, y + 0.9, x + 5.5, y + 3.25), (-1500, 1500), (-1.5, 1.5))
            draw_loop(c, at, *ways(1.2, 900, 150, 1500), colour=NEO)
            draw_loop(c, at, *ways(1.2, 40, 60, 1500, n=400), colour=IRON, fill=False, width=1.6)
            words(c, x + 3.15, y + 0.5, "hard: wide, soft: narrow")
        if i == 3:
            a, b, w, h = x + 1.1, y + 0.95, 4.2, 2.0
            rect(c, a, b, a + w / 2, b + h / 2, colour="#0F766E", width=1.6, fill=tint("#0F766E", 0.75))
            c.segment((a, b + h), (a + w, b), color=LINE, width=2.2)
            c.path([(a, b), (a + w + 0.4, b)], arrow="->", width=1.0)
            c.path([(a, b), (a, b + h + 0.35)], arrow="->", width=1.0)
            words(c, a - 0.12, b + h, r"$B_\mathrm{r}$", pos="left")
            words(c, a + w / 4, b + h / 4, r"$(BH)_\mathrm{max}$")
            words(c, x + 3.15, y + 0.5, "the job sets the volume")
    says(c, 13.35, 0.22, "drawn")
