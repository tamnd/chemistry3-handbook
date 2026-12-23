"""I1, Chapter 12, Section 3: the shapes of the xenon fluorides, and four electrons for three atoms."""

import math

import numpy as np
from _i1_12 import MARK, PUSH, WRONG, ball, card, disc, drop, page, rung, say, shape

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch
from chb.figlib import domains as dom
from chb.figlib import elements as el

BELT = [(math.cos(math.radians(a)), 0.0, math.sin(math.radians(a))) for a in (90, 210, 330)]
POLES = [(0.0, 1.0, 0.0), (0.0, -1.0, 0.0)]
CROSS = [(1.0, 0.0, 0.0), (0.0, 0.0, 1.0), (-1.0, 0.0, 0.0), (0.0, 0.0, -1.0)]
SIX = [*CROSS, *POLES]


def pushed(angle=24.0):
    """Six bonds of XeF6 with a lone pair in the middle of one face: the three bonds round it bend away by `angle` degrees.
    The true bend is smaller."""
    axis = np.array([1.0, 1.0, 1.0]) / math.sqrt(3)
    out = []
    for d in np.array(SIX, float):
        if d @ axis > 0:
            across = d - (d @ axis) * axis
            across /= np.linalg.norm(across)
            t = math.acos(d @ axis) + math.radians(angle)
            d = math.cos(t) * axis + math.sin(t) * across
        out.append(tuple(d))
    return out, tuple(axis)


@figure("i1-12-three-views-xenon-fluoride", size=(FULL, 2.35), panels=3, kind="three-views",
        alt="Three views of xenon difluoride. What you see: colourless crystals behind a thick round window. What the particles do: "
            "straight molecules F Xe F, side by side. What the symbols say: the formula XeF2 with a line for each bond, and minus 107 "
            "kilojoules per mole for its formation as a gas.")
def three_views(see, do, symbols):
    ch.three_views(see, do, symbols, height=9.4)
    c = see
    c.circle((5, 4.8), 3.9, fill="#AEB6BF", color="ink", width=1.3)
    c.circle((5, 4.8), 2.9, fill="#E8EFF3", color="ink", width=1.0)
    for a in range(0, 360, 60):
        c.polygon(disc(5 + 3.4 * math.cos(math.radians(a)), 4.8 + 3.4 * math.sin(math.radians(a)), 0.28, n=7), fill="#D7DBE0", width=0.7)
    for x, y, s in ((3.6, 3.5, 0.8), (5.0, 3.2, 0.95), (6.4, 3.6, 0.8), (4.4, 4.6, 0.75), (5.7, 4.6, 0.7)):
        c.polygon([(x - s, y - 0.5 * s), (x + 0.2 * s, y - 0.75 * s), (x + s, y - 0.2 * s), (x + 0.6 * s, y + 0.65 * s), (x - 0.6 * s, y + 0.55 * s)],
                  fill="#FBFDFE", color="#64748B", width=0.8)
        c.segment((x + 0.2 * s, y - 0.75 * s), (x + 0.6 * s, y + 0.65 * s), color="#94A3B8", width=0.5)
    c = do
    for i in range(3):
        for j in range(2):
            x, y = 1.9 + 3.1 * i, 2.5 + 4.4 * j
            for s in (-1, 1):
                c.segment((x, y), (x, y + 1.45 * s), width=2.0, color="muted")
                ball(c, x, y + 1.45 * s, "F", 0.52, show="none")
            ball(c, x, y, "Xe", 0.8)
    c = symbols
    for x, s in ((1.6, "F"), (5.0, "Xe"), (8.4, "F")):
        c.label((x, 7.4), rf"\mathrm{{{s}}}", pos="center", size="large")
    c.segment((2.3, 7.4), (4.1, 7.4), width=1.6)
    c.segment((5.9, 7.4), (7.7, 7.4), width=1.6)
    c.label((5, 4.9), r"\mathrm{XeF_2(g)}", pos="center", size="small")
    c.label((5, 3.2), r"\Delta_\mathrm{f}H = -107", pos="center", size="small")
    c.text((5, 1.8), "kJ/mol", size="small")


@figure("i1-12-domains-counted", size=(FULL, 2.6), panels=3, kind="molecule-3d",
        alt="Three xenon atoms with their pairs as drops. Five pairs: two fluorine atoms at the poles and three lone pairs on a "
            "belt. Six pairs: four fluorine atoms in a square and a lone pair above and below. Seven pairs: six fluorine atoms and "
            "one lone pair between three of them.")
def domains_counted(a, b, d):
    six, axis = pushed()
    for c, words, places, lone, turn, tilt in ((a, "5 pairs: 2 bonds, 3 lone pairs", POLES, BELT, 20, 14), (b, "6 pairs: 4 bonds, 2 lone pairs", CROSS, POLES, 28, 18),
                                               (d, "7 pairs: 6 bonds, 1 lone pair", six, [axis], -20, 14)):
        c.view(-2.1, 2.1, -2.6, 2.2)
        shape(c, (0, 0), places, ["F"] * len(places), lone, turn=turn, tilt=tilt, scale=1.15)
        c.caption = words


@figure("i1-12-xef2-line", size=(FULL, 2.3), panels=2, kind="molecule-3d",
        alt="Xenon difluoride from two sides. Left, from the side: a straight line F Xe F, 197 picometres for each bond, with three "
            "lone pairs round the middle. Right, nearly from the end: one fluorine atom in front of the xenon atom and the three "
            "lone pairs at 120 degrees to each other.")
def xef2(a, b):
    a.view(-3.2, 3.2, -2.75, 2.25)
    shape(a, (0, 0), POLES, ["F", "F"], BELT, turn=15, tilt=10, scale=1.35)
    a.text((0.75, 1.2), "197 pm", pos="right", gap=0, size="footnotesize")
    a.caption = "from the side"
    b.view(-3.2, 3.2, -2.75, 2.25)
    shape(b, (0, 0), POLES, ["F", "F"], BELT, turn=0, tilt=74, scale=1.35)
    b.caption = "nearly from the end: 120° on the belt"


@figure("i1-12-xef4-square", size=(FULL, 2.3), panels=2, kind="molecule-3d",
        alt="Xenon tetrafluoride from two sides. Left, from above: four fluorine atoms in a flat square round xenon, 195 "
            "picometres, 90 degrees. Right, from the side: the square is hardly more than a line, with one lone pair above and one "
            "below.")
def xef4(a, b):
    turn = 45
    a.view(-3.2, 3.2, -2.75, 2.25)
    shape(a, (0, 0), CROSS, ["F"] * 4, turn=turn, tilt=90, scale=1.45)
    a.text((1.75, 0.55), "195 pm", pos="right", gap=0, size="footnotesize")
    a.text((0, 1.2), "90°", size="footnotesize")
    a.path(disc(0, 0, 0.85, 45, 135, 20), width=0.8)
    a.caption = "from above"
    b.view(-3.2, 3.2, -2.75, 2.25)
    shape(b, (0, 0), CROSS, ["F"] * 4, POLES, turn=20, tilt=8, scale=1.45)
    b.text((0.7, 1.45), "lone pair", pos="right", gap=0, size="footnotesize")
    b.text((0.7, -1.45), "lone pair", pos="right", gap=0, size="footnotesize")
    b.caption = "from the side"


def lobes(c, x, y, sign, r=0.42, pale=0.0, reach=0.36):
    """A p orbital along the line: two drops, teal where the wave is positive and white where it is negative."""
    if not sign:
        c.circle((x, y), 0.09, fill="ink", color=None)
        return
    for s in (-1, 1):
        tip = np.array([x, y])
        mid = tip + s * np.array([reach + 0.12, 0.0])
        c.path(dom.outline(tip, mid, r * 0.72), closed=True, fill=tint(MARK, 0.25 + pale) if s * sign > 0 else "white", color="ink", width=0.8)
    c.circle((x, y), 0.07, fill="ink", color=None)


@figure("i1-12-four-electrons-three-atoms", size=(FULL, 3.1), kind="orbital",
        alt="Three p orbitals in a line, on fluorine, xenon and fluorine, give three levels. In the lowest the neighbours meet with "
            "equal signs, and it holds two electrons. In the middle one xenon has no part, and it holds two electrons too. The "
            "highest has opposite signs between the neighbours and is empty.")
def four_electrons(c):
    page(c, FULL, 3.1)
    rows = ((6.3, (1, -1, 1), "", "drives apart, empty", PUSH), (4.05, (1, 0, 1), "ud", "sits on the two ends", "#6B7280"),
            (1.8, (1, 1, 1), "ud", "binds all three", MARK))
    # The sign that makes neighbours meet with one sign: along a line, p orbitals must alternate to overlap well.
    waves = {"binds all three": (1, -1, 1), "sits on the two ends": (1, 0, -1), "drives apart, empty": (1, 1, 1)}
    for y, _, filled, words, tone in rows:
        for x, s in zip((4.9, 6.7, 8.5), waves[words], strict=True):
            lobes(c, x, y, s)
        rung(c, 1.6, y, 1.7, color=tone, width=2.2)
        for k, _d in enumerate(filled):
            u = 2.25 + 0.4 * k
            c.arrow((u, y + (-0.38 if k == 0 else 0.38)), (u, y + (0.38 if k == 0 else -0.38)), width=1.4)
        say(c, 10.0, y, words, color=tone)
    c.arrow((0.75, 1.1), (0.75, 7.1), width=1.3)
    c.text((0.75, 7.15), "energy", pos="above", gap=2, size="footnotesize")
    for x, s in ((4.9, "F"), (6.7, "Xe"), (8.5, "F")):
        c.label((x, 0.75), rf"\mathrm{{{s}}}", pos="center", size="normalsize", color=el.word_colour(s))
    c.text((11.0, 0.75), "colour: sign of the wave", size="footnotesize", color="muted")


@figure("i1-12-bridge-against-line", size=(FULL, 2.2), kind="orbital",
        alt="Left, a bridge in diborane: a hydrogen atom between two boron atoms, held by one pair, 2 electrons for 3 atoms. Right, "
            "xenon difluoride: xenon between two fluorine atoms, held by one pair, and one more pair at the two ends, 4 electrons "
            "for 3 atoms.")
def bridge(c):
    page(c, FULL, 2.2)
    card(c, 0.25, 0.3, 6.5, 5.35, fill="#FBFAF5", color="muted")
    card(c, 6.9, 0.3, 13.2, 5.35, fill="#F3F8F7", color="muted")
    c.text((3.4, 4.95), "bridge in diborane", size="footnotesize")
    c.text((10.05, 4.95), "line in xenon difluoride", size="footnotesize")
    pts = [(1.6, 2.35), (2.4, 3.3), (3.4, 3.95), (4.4, 3.3), (5.2, 2.35), (4.3, 2.75), (3.4, 3.05), (2.5, 2.75)]
    c.path([*pts, pts[0]], closed=True, smooth=True, fill=tint(MARK, 0.65), color=MARK, width=0.9)
    ball(c, 1.75, 2.45, "B", 0.42)
    ball(c, 5.05, 2.45, "B", 0.42)
    ball(c, 3.4, 3.5, "H", 0.3)
    c.polygon(disc(10.05, 3.2, 1.0, 0, 360, 80) and [(10.05 + 2.45 * math.cos(t), 3.2 + 0.72 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 90)],
              fill=tint(MARK, 0.65), color=MARK, width=0.9)
    for x, a in ((8.1, 180), (12.0, 0)):
        drop(c, x, 3.2, a, length=0.98, width=0.3, fill=PUSH, dots=False)
        ball(c, x, 3.2, "F", 0.38)
    ball(c, 10.05, 3.2, "Xe", 0.5)
    for x, words in ((3.4, ("3 atoms, 2 electrons", "the pair binds")), (10.05, ("3 atoms, 4 electrons", "one pair binds, one sits at the ends"))):
        say(c, x, 1.15, words, pos="center", step=0.45)
    for x in (3.28, 3.52):
        c.circle((x, 2.6), 0.06, fill="ink", color=None)
    c.segment((3.4, 2.7), (3.4, 3.1), width=0.5, color="muted")


@figure("i1-12-xef6-restless", size=(FULL, 2.6), kind="energy-profile",
        alt="Three shapes of xenon hexafluoride and their heights. At 0 the shape with a lone pair in the middle of three bonds that "
            "are pushed apart, at 4.5 a second bent shape, at 7.5 kilojoules per mole the perfect octahedron. A dashed line at 2.5 "
            "marks RT at room temperature.")
def xef6(c):
    page(c, FULL, 2.6)
    y = lambda e: 0.95 + 0.32 * e                                                                   # noqa: E731
    c.arrow((1.0, 0.7), (1.0, 4.0), width=1.2)
    c.text((0.2, 4.1), "kJ/mol", pos="above right", gap=0, size="footnotesize")
    for e in (0, 2.5, 4.5, 7.5):
        c.segment((0.9, y(e)), (1.0, y(e)), width=0.9)
        c.text((0.85, y(e)), f"{e:g}", pos="left", gap=1, size="footnotesize")
    c.segment((1.0, y(2.5)), (13.0, y(2.5)), color=WRONG, dash="dashed", width=1.2)
    c.text((13.0, y(2.5)), "RT at 25 °C", pos="above left", gap=2, size="footnotesize", color=WRONG)
    six, axis = pushed(26)
    edge = np.array([1.0, 1.0, 0.0]) / math.sqrt(2)
    two = []
    for d in np.array(SIX, float):
        if d @ edge > 0.1:
            across = d - (d @ edge) * edge
            across /= np.linalg.norm(across)
            t = math.radians(45 + 18)
            d = math.cos(t) * edge + math.sin(t) * across
        two.append(tuple(d))
    for x, e, turn, places, lone, words in ((3.0, 0.0, 45, six, [axis], ("pushes three", "bonds away")), (6.9, 4.5, 25, two, [tuple(edge)], ("pushes two", "bonds away")),
                                      (10.8, 7.5, -60, SIX, [], ("perfect", "octahedron"))):
        rung(c, x - 1.2, y(e), 2.4, width=2.2)
        shape(c, (x - 0.5, y(e) + 1.35), places, ["F"] * 6, lone, turn=turn, tilt=16, scale=0.72, radii=(0.46, 0.3), show=False)
        say(c, x + 0.62, y(e) + 1.35, words)


@figure("i1-12-check-shape-xeo3", size=(0.8 * FULL, 2.0), panels=2, kind="structure",
        alt="Left, a xenon atom with three oxygen atoms, drawn flat with three lines and no lone pair. Right, an empty frame for the "
            "pairs: a xenon atom with four empty places at the corners of a tetrahedron.")
def check_xeo3(a, b):
    a.view(-2.2, 2.2, -2.2, 2.0)
    for ang in (90, 210, 330):
        u, v = 1.35 * math.cos(math.radians(ang)), 1.35 * math.sin(math.radians(ang)) - 0.1
        for s in (-0.07, 0.07):
            n = (-math.sin(math.radians(ang)) * s, math.cos(math.radians(ang)) * s)
            a.segment((n[0], n[1] - 0.1), (u + n[0], v + n[1]), width=1.2)
        ball(a, u, v, "O", 0.36)
    ball(a, 0, -0.1, "Xe", 0.5)
    a.caption = "a flat sketch"
    b.view(-2.2, 2.2, -2.2, 2.0)
    for u, v in ((0, 1.4), (-1.35, -0.55), (1.35, -0.4), (0.25, -1.35)):
        b.segment((0, 0), (0.75 * u, 0.75 * v), width=1.0, color="muted", dash="dashed")
        b.circle((u, v), 0.36, fill="white", color="muted", dash="dashed", width=1.0)
        b.text((u, v), "?", size="small")
    ball(b, 0, 0, "Xe", 0.5)
    b.caption = "four places for four pairs"
