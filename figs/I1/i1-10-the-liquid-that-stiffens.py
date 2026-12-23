"""I1, Chapter 10, Section 2: the viscosity of liquid sulfur, rings and chains, the red pieces, and plastic sulfur."""

import math

import numpy as np
from _i1_10 import (DOWN, MARK, ORANGE, RED, SULFUR, UP, WRONG, YELLOW, Axes, N, beads, box, cross, noodle, page, scatter, small_ring,
                    ten, viscosity)
from chb.figlib import FULL, figure, tint

COLOURS = "real"   # dark mode of the site keeps them


def degrees(t):
    return rf"{t}\,^\circ\mathrm{{C}}"


def liquid(c, place, colour, rings, chains, seed, atoms=0.062, ring=0.2, pieces=(), pale=0.45):
    """A piece of the liquid in the box `place`: chains [number of atoms], whole rings, and small pieces [number of atoms]."""
    x0, y0, x1, y1 = place
    box(c, x0, y0, x1, y1, fill=tint(colour, pale), width=0.9)
    area = (x0 + 0.16, y0 + 0.16, x1 - 0.16, y1 - 0.16)
    taken = []
    for i, n in enumerate(chains):
        start = (x0 + 0.4 + (x1 - x0 - 0.8) * ((i * 0.618 + 0.2) % 1), y0 + 0.4 + (y1 - y0 - 0.8) * ((i * 0.37 + 0.3) % 1))
        pts = noodle(n, start, area, seed + i, step=0.15)
        beads(c, pts, atoms, SULFUR, width=0.9, free=(0, n - 1))
        taken += pts
    small = (x0 + 0.34, y0 + 0.34, x1 - 0.34, y1 - 0.34)
    spots = scatter(rings, small, 2.4 * ring, seed + 50, taken)
    for i, p in enumerate(spots):
        small_ring(c, p, ring, seed + i, atoms)
    for i, (n, p) in enumerate(zip(pieces, scatter(len(pieces), small, 0.62, seed + 90, taken + spots), strict=True)):
        a = 47 * i
        q = [np.array(p) + 0.15 * np.array(((j - (n - 1) / 2) * math.cos(math.radians(a)) - (0.4 * (j % 2)) * math.sin(math.radians(a)),
                                            (j - (n - 1) / 2) * math.sin(math.radians(a)) + (0.4 * (j % 2)) * math.cos(math.radians(a)))) for j in range(n)]
        beads(c, q, 0.075, RED, width=1.0)


@figure("i1-10-stiffness-over-heat", size=(FULL, 3.4), kind="graph",
        alt="A graph of the viscosity of liquid sulfur from 116 to 316 degrees Celsius, with a scale in powers of ten. It falls from 0.012 to 0.0066 pascal "
            "seconds at 154 degrees, jumps up by a factor of a thousand and more at 159, reaches 93 at 188 and falls to 1.8 at 316.")
def stiffness(c):
    page(c, FULL, 3.4)
    pts = viscosity()
    a = Axes(c, (1.6, 1.15, 13.1, 8.0), (100, 330), (1e-3, 1e3), [(t, str(t)) for t in range(100, 330, 50)], [(10.0 ** k, ten(k)) for k in range(-3, 4)], ylog=True)
    left, right = [p for p in pts if p[0] < 159.5], [p for p in pts if p[0] > 159.5]
    assert max(p[0] for p in left) < 159.5 and min(p[0] for p in right) > 162
    top = max(pts, key=lambda p: p[1])
    assert abs(top[0] - 187.8) < 0.1 and abs(top[1] - 93) < 0.5
    c.segment(a(159, 1e-3), a(159, 1e3), color=MARK, width=1.0, dash="dashed")
    c.path([a(*left[-1]), a(*right[0])], color=ORANGE, width=2.0, dash="dotted")
    c.path([a(*p) for p in left], color="#C79A10", width=2.4)
    c.path([a(*p) for p in right], color=RED, width=2.4)
    for t, eta in pts:
        c.circle(a(t, eta), 0.085, fill=YELLOW if t < 160 else ORANGE if t < 240 else RED, width=0.5)
    c.label(a(159, 1e3), degrees(159), pos="below left", gap=5, size="small", color=MARK)
    c.label(a(*top), rf"93\ \text{{at}}\ {degrees(188)}", pos="above right", gap=5, size="small")
    low = min(pts, key=lambda p: p[1])
    assert abs(low[1] - 0.0066) < 0.0001 and abs(low[0] - 154) < 1
    c.label(a(*low), rf"0.0066\ \text{{at}}\ {degrees(154)}", pos="below left", gap=4, size="small")
    c.text(a(118, 0.05), "rings", pos="right", gap=0, size="small", color="muted")
    c.text(a(222, 0.33), "long chains, then shorter ones", pos="center", gap=0, size="small", color="muted")
    c.label((1.6, 8.35), r"\text{viscosity in Pa s}", pos="right", gap=0, size="small")
    c.label((13.1, 0.3), r"\text{temperature in }{}^\circ\mathrm{C}", pos="left", gap=0, size="small")


@figure("i1-10-rings-open-to-chains", size=(FULL, 2.2), kind="particles",
        alt="Three drawings of liquid sulfur. At 140 degrees Celsius only rings of eight. At 190 two chains wander through many rings. At 300 five shorter chains "
            "with fewer rings between them.")
def rings_to_chains(c):
    page(c, FULL, 2.2)
    for i, (t, colour, rings, chains, words) in enumerate(((140, YELLOW, 22, (), "rings"), (190, ORANGE, 11, (92, 88), "rings and long chains"),
                                                          (300, RED, 5, (38, 34, 36, 32, 40), "more and shorter chains"))):
        x = 0.1 + 4.48 * i
        liquid(c, (x, 0.75, x + 4.3, 4.85), colour, rings, chains, 11 + 100 * i, ring=0.23, pale=0.55 if i < 2 else 0.72)
        c.label((x + 2.15, 5.2), degrees(t), pos="center", gap=0, size="normalsize")
        c.text((x + 2.15, 0.35), words, pos="center", gap=0, size="small")


@figure("i1-10-why-chains-win", size=(0.9 * FULL, 2.7), kind="graph",
        alt="A straight line that falls from plus 1.2 kilojoules for each mole at 400 kelvin through zero at 432 to minus 3.2 at 520. Left of 432 a ring is drawn, right of it "
            "a chain.")
def chains_win(c):
    page(c, 0.9 * FULL, 2.7)
    ds = 16000 / 432
    a = Axes(c, (1.6, 0.95, 11.9, 6.15), (390, 530), (-4, 2), [(t, str(t)) for t in range(400, 521, 20)],
             [(v, f"{v}".replace("-", "{-}")) for v in range(-4, 3, 2)])
    assert abs(N["one more ring"] - 16.0) < 0.05

    def g(t):
        return 16.0 - t * ds / 1000
    assert abs(g(473) + 1.5) < 0.03
    c.segment(a(390, 0), a(530, 0), width=1.2)
    c.segment(a(396, g(396)), a(432, 0), color=UP, width=2.4)
    c.segment(a(432, 0), a(526, g(526)), color=DOWN, width=2.4)
    c.circle(a(432, 0), 0.11, fill="white", width=1.2)
    c.label(a(432, 0), r"432\ \mathrm{K}", pos="above right", gap=5, size="small")
    c.circle(a(473, g(473)), 0.09, fill=DOWN, width=0.6)
    c.label(a(473, g(473)), rf"{{-}}1.5\ \text{{at}}\ {degrees(200)}", pos="above right", gap=5, size="small", color=DOWN)
    x, y = a(409, -2.0)
    small_ring(c, (x, y), 0.5, 4, 0.13)
    c.text((x, y - 1.0), "rings win", pos="center", gap=0, size="small", color=UP)
    x, y = a(496, 1.15)
    beads(c, [(x + 0.24 * (i - 6), y + 0.13 * (1 if i % 2 else -1) + 0.1 * math.sin(i / 2)) for i in range(13)], 0.12, SULFUR, width=1.3, free=(0, 12))
    c.text((x, y - 0.55), "chains win", pos="center", gap=0, size="small", color=DOWN)
    c.label((1.6, 6.5), r"\Delta G\ \text{in kJ/mol}", pos="right", gap=0, size="small")
    c.label((11.9, 0.2), r"T\ \text{in K}", pos="left", gap=0, size="small")


@figure("i1-10-who-makes-it-red", size=(0.95 * FULL, 2.3), kind="particles",
        alt="Two pairs of pictures. Left, a yellow liquid and the rings of eight in it. Right, a deep red liquid with chains, rings and small red pieces of three, four "
            "and five atoms.")
def red(c):
    page(c, 0.95 * FULL, 2.3)
    for x, colour, words, rings, chains, pieces in ((0.1, YELLOW, "yellow", 13, (), ()), (6.5, RED, "red", 3, (30, 26), (3, 4, 5, 3, 4, 5, 3))):
        c.rounded_rect(x + 0.1, 1.2, x + 1.5, 4.7, 0.25, color="#5B6B7A", width=1.4)
        c.rounded_rect(x + 0.14, 1.24, x + 1.46, 3.7, 0.2, color=None, fill=colour)
        c.text((x + 0.8, 0.75), words, pos="center", gap=0, size="small")
        c.text((x + 0.8, 5.3), "what you see", pos="center", gap=0, size="small", color="muted")
        c.text((x + 4.0, 5.3), "what is in it", pos="center", gap=0, size="small", color="muted")
        c.arrow((x + 1.65, 2.9), (x + 2.05, 2.9), color="muted", width=1.2)
        liquid(c, (x + 2.15, 1.2, x + 5.95, 4.95), colour, rings, chains, 41 if rings > 5 else 77, ring=0.23, pieces=pieces, pale=0.55 if rings > 5 else 0.8)
    c.text((4.15, 0.75), "rings of eight", pos="center", gap=0, size="small")
    c.label((10.55, 0.75), r"\text{the red pieces: }\mathrm{S_3},\ \mathrm{S_4},\ \mathrm{S_5}", pos="center", gap=0, size="small", color=RED)


@figure("i1-10-plastic-sulfur", size=(0.95 * FULL, 2.4), kind="particles",
        alt="Left, a tangle of three long chains, marked soft like rubber. Middle, the same piece pulled long: the chains lie side by side. Right, later: rings of eight in "
            "rows, marked yellow and brittle.")
def plastic(c):
    page(c, 0.95 * FULL, 2.4)
    box(c, 0.1, 1.3, 3.9, 4.9, fill=tint(ORANGE, 0.7), width=0.9)
    for i in range(3):
        beads(c, noodle(74, (0.8 + 1.1 * i, 2.3 + 0.7 * i), (0.28, 1.48, 3.72, 4.72), 5 + i, step=0.15), 0.062, SULFUR, width=0.9, free=(0, 73))
    box(c, 4.45, 2.35, 8.95, 3.85, fill=tint(ORANGE, 0.7), width=0.9)
    for i in range(4):
        y = 2.67 + 0.29 * i
        beads(c, [(4.65 + 0.147 * j, y + 0.045 * (1 if j % 2 else -1) + 0.05 * math.sin(j / 5 + i)) for j in range(29)], 0.062, SULFUR, width=0.9,
              free=(0,) if i % 2 else (28,))
    c.arrow((3.98, 3.1), (4.38, 3.1), color="muted", width=1.6)
    c.arrow((9.03, 3.1), (9.43, 3.1), color="muted", width=1.6)
    box(c, 9.5, 1.3, 12.7, 4.9, fill=tint(YELLOW, 0.55), width=0.9)
    for j in range(5):
        for i in range(4):
            small_ring(c, (9.98 + 0.75 * i, 1.72 + 0.69 * j), 0.26, 3, 0.062)
    for x, top, low in ((2.0, "fresh", "soft like rubber"), (6.7, "pulled", "the chains line up"), (11.1, "later", "yellow and brittle")):
        c.text((x, 5.35), top, pos="center", gap=0, size="normalsize")
        c.text((x, 0.75), low, pos="center", gap=0, size="small")


@figure("i1-10-misconception-melts-to-atoms", size=(0.95 * FULL, 2.45), kind="particles",
        alt="Two pictures of melting. Left, crossed out: rings in rows become single atoms. Right: rings in rows become rings that lie in disorder and are still rings.")
def misconception(c):
    page(c, 0.95 * FULL, 2.45)
    for x, right in ((0.1, False), (6.6, True)):
        for x0 in (x, x + 3.35):
            box(c, x0, 1.35, x0 + 2.6, 4.75, fill=tint(YELLOW, 0.62), width=0.9)
        for j in range(4):
            for i in range(3):
                small_ring(c, (x + 0.52 + 0.78 * i, 1.8 + 0.83 * j), 0.27, 3, 0.066)
        c.arrow((x + 2.7, 3.05), (x + 3.25, 3.05), color=UP, width=1.8)
        area = (x + 3.7, 1.7, x + 5.6, 4.4)
        if right:
            for i, p in enumerate(scatter(9, area, 0.66, 8)):
                small_ring(c, p, 0.27, 20 + i, 0.066)
        else:
            for p in scatter(60, (x + 3.5, 1.5, x + 5.8, 4.6), 0.24, 9):
                c.circle(p, 0.075, n=24, fill=SULFUR, color="ink", width=0.4)
            cross(c, x + 3.35, 1.35, x + 5.95, 4.75)
        c.text((x + 1.3, 5.15), "solid", pos="center", gap=0, size="small", color="muted")
        c.text((x + 4.65, 5.15), "liquid", pos="center", gap=0, size="small", color="muted")
        c.text((x + 4.65, 0.85), "still rings" if right else "single atoms", pos="center", gap=0, size="small", color=MARK if right else WRONG)
        c.text((x + 1.3, 0.85), "rings in rows", pos="center", gap=0, size="small")
    c.segment((6.35, 0.6), (6.35, 5.3), color="light", width=1.0)
