"""I1, Chapter 10, Section 1: sulfur in three views, two bills for eight atoms, why the size decides, and the crown."""

import math

import numpy as np
from _i1_10 import (DOWN, MARK, OXYGEN, S8_ANGLE, STICK, SULFUR, WRONG, YELLOW, N, box, ce, crown,
                    model, page, say)
from chb.figlib import FULL, figure, tint
from chb.figlib import elements as el

COLOURS = "real"   # dark mode of the site keeps them


@figure("i1-10-three-views-sulfur", size=(FULL, 2.35), kind="three-views",
        alt="Three panels. What you see: a clear yellow crystal with eight sloping faces. What the particles do: rings of eight atoms, stacked beside each other "
            "with gaps between them. What the symbols say: S 8, and under it S, the short form.")
def three_views(c):
    page(c, FULL, 2.35)
    for x0, x1, title in ((0.1, 4.4, "what you see"), (4.6, 8.9, "what the particles do"), (9.1, 13.36, "what the symbols say")):
        box(c, x0, 0.1, x1, 5.1)
        c.text(((x0 + x1) / 2, 5.5), title, pos="center", gap=0, size="small")
    # a crystal with the faces of a long double pyramid
    top, low, mid = (2.3, 4.7), (2.2, 0.45), [(1.05, 2.75), (2.05, 2.2), (3.4, 2.45), (2.6, 3.0)]
    for a, b, shade in ((0, 1, 0.1), (1, 2, 0.35)):
        c.polygon([top, mid[a], mid[b]], fill=tint(YELLOW, shade), color="#8A7210", width=0.9)
        c.polygon([low, mid[a], mid[b]], fill=tint(YELLOW, shade - 0.1 if shade > 0.2 else 0.0), color="#8A7210", width=0.9)
    c.polygon([(1.62, 3.15), (1.98, 2.75), (2.12, 3.85)], fill="white", color=None, opacity=0.5)
    # rings side by side, each one tilted in the same way
    for j in range(3):
        for i in range(3):
            x, y = 5.35 + 1.4 * i, 1.0 + 1.55 * j
            model(c, (x, y), 0.5 / 235.4, [(p, "S", 0.1) for p in crown()], [(k, (k + 1) % 8) for k in range(8)], turn=10, tilt=48, stick=1.3, fade=0.35)
    c.label((11.23, 3.3), ce("S8"), pos="center", gap=0, size="LARGE")
    c.text((11.23, 1.75), "short in equations:", pos="center", gap=0, size="small", color="muted")
    c.label((11.23, 1.1), ce("S"), pos="center", gap=0, size="Large")


@figure("i1-10-twos-and-eights", size=(0.95 * FULL, 3.2), kind="energy-profile",
        alt="Two falls from eight free atoms at the top. Left, oxygen: four pairs lie at 1992, deeper than a ring of eight at 1152, which is drawn with a broken "
            "outline. Right, sulfur: the ring of eight lies at 2128, deeper than four pairs at 1716. In kilojoules for each mole.")
def twos_and_eights(c):
    w = 2.54 * 0.95 * FULL
    page(c, 0.95 * FULL, 3.2)
    top, k = 7.1, 5.0 / 2128
    double, single = {"O": 498, "S": 429}, {"O": 144, "S": 266}
    assert all(say(N[f"{s}={s}"], double[s]) and say(N[f"{s}-{s}"], single[s]) for s in "OS")
    c.segment((0.3, top), (w - 0.3, top), width=1.6)
    c.label((w / 2, top), r"\text{8 free atoms}", pos="above", gap=4, size="small")
    for s, x0 in (("O", 0.45), ("S", 6.75)):
        for x, value, way in ((x0 + 1.35, 4 * double[s], "pairs"), (x0 + 4.45, 8 * single[s], "ring")):
            wins = value == max(4 * double[s], 8 * single[s])
            y = top - k * value
            c.arrow((x - 1.05, top), (x - 1.05, y), color=DOWN if wins else "muted", width=2.6 if wins else 1.4)
            c.segment((x - 1.3, y), (x + 1.35, y), width=2.0 if wins else 1.0)
            words = rf"4\times {double[s]}={value}" if way == "pairs" else rf"8\times {single[s]}={value}"
            c.label((x - 0.92, y + 0.36), words, pos="right", gap=0, size="small", color=DOWN if wins else "muted")
            if way == "pairs":
                for i in range(4):
                    px, py = x - 0.62 + 1.1 * (i % 2), y - 0.45 - 0.55 * (i // 2)
                    for d in (-0.045, 0.045):
                        c.segment((px, py + d), (px + 0.42, py + d), color=STICK, width=1.0)
                    for q in (px, px + 0.42):
                        c.circle((q, py), 0.14, fill=el.colour(s), width=0.5)
            else:
                pts = [(x + 0.1 + 0.62 * math.cos(math.radians(45 * i + 22.5)), y - 0.85 + 0.62 * math.sin(math.radians(45 * i + 22.5))) for i in range(8)]
                for i in range(8):
                    c.segment(pts[i], pts[i - 1], color=STICK, width=1.1, dash="dashed" if s == "O" else "solid")
                for p in pts:
                    c.circle(p, 0.14, fill="white" if s == "O" else SULFUR, color=OXYGEN if s == "O" else "ink", width=0.9 if s == "O" else 0.5,
                             dash="dashed" if s == "O" else "solid")
    c.segment((w / 2, 0.3), (w / 2, top - 0.1), color="light", width=1.0)
    c.text((3.35, 0.25), "oxygen", pos="center", gap=0, size="normalsize")
    c.text((9.65, 0.25), "sulfur", pos="center", gap=0, size="normalsize")


def lobe(c, at, along, long, wide, fill, opacity=0.75, color="ink"):
    """An egg of cloud that starts at `at` and points along the angle `along`."""
    a = math.radians(along)
    pts = []
    for i in range(49):
        t = 2 * math.pi * i / 48
        u, v = long * (1 - math.cos(t)) / 2, wide * math.sin(t) * (0.62 - 0.38 * math.cos(t)) / 0.8
        pts.append((at[0] + u * math.cos(a) - v * math.sin(a), at[1] + u * math.sin(a) + v * math.cos(a)))
    c.polygon(pts, fill=fill, color=color, width=0.5, opacity=opacity)


@figure("i1-10-size-decides", size=(0.95 * FULL, 3.6), kind="drawing",
        alt="Four drawings at one scale. Top left, two oxygen atoms 121 picometres apart with clouds above and below that meet in the middle. Top right, two sulfur "
            "atoms 189 apart, where the clouds hardly meet. Bottom left, two oxygen atoms at 145 with lone pairs that run into each other. Bottom right, two "
            "sulfur atoms at 206 with room between the lone pairs.")
def size_decides(c):
    page(c, 0.95 * FULL, 3.6)
    k = 0.0165                                          # cm for one pm
    pale = "#9FC3E6"
    for s, x, core, long, wide in (("O", 3.6, 0.34, 1.2, 0.98), ("S", 9.5, 0.5, 1.5, 1.24)):
        # the double bond: two p clouds side by side
        d = k * {"O": 120.8, "S": 189}[s]
        y = 6.9
        for q in (-1, 1):
            for up in (90, -90):
                lobe(c, (x + q * d / 2, y), up + q * (10 if up > 0 else -10), long, wide, pale)
        c.segment((x - d / 2, y), (x + d / 2, y), color=STICK, width=2.0)
        for q in (-1, 1):
            c.circle((x + q * d / 2, y), core * 0.62, fill=el.colour(s), width=0.8)
        c.label((x, 5.2), rf"{'121' if s == 'O' else '189'}\ \mathrm{{pm}}", pos="center", gap=0, size="small")
        c.text((x, 4.72), "good hold" if s == "O" else "poor hold", pos="center", gap=0, size="small", color=MARK if s == "O" else WRONG)
        # the single bond: lone pairs that point to the neighbour
        d = k * {"O": 145.2, "S": 205.9}[s]
        y = 2.35
        c.segment((x - d / 2, y), (x + d / 2, y), color=STICK, width=2.0)
        for q in (-1, 1):
            for up in (1, -1):
                lobe(c, (x + q * d / 2, y), up * (90 + 14 * q), 0.95 if s == "O" else 1.1, 1.05, "#F0B9C4")
        for q in (-1, 1):
            c.circle((x + q * d / 2, y), core * 0.62, fill=el.colour(s), width=0.8)
        c.label((x, y - 1.3), rf"{'145' if s == 'O' else '206'}\ \mathrm{{pm}}", pos="center", gap=0, size="small")
        c.text((x, y - 1.75), "the pairs push" if s == "O" else "room enough", pos="center", gap=0, size="small", color=WRONG if s == "O" else MARK)
        c.text((x, 8.75), "oxygen" if s == "O" else "sulfur", pos="center", gap=0, size="normalsize")
    c.segment((0.2, 4.35), (12.6, 4.35), color="light", width=1.0)
    c.text((0.15, 7.35), "double", pos="right", gap=0, size="small")
    c.text((0.15, 6.9), "bond", pos="right", gap=0, size="small")
    c.text((0.15, 2.8), "single", pos="right", gap=0, size="small")
    c.text((0.15, 2.35), "bond", pos="right", gap=0, size="small")


@figure("i1-10-crown-of-eight", size=(0.85 * FULL, 2.6), kind="structure",
        alt="The ring of eight sulfur atoms twice. From the side it goes up and down like a crown, with one bond of 205.9 picometres and one angle of 107.9 degrees. From "
            "above it is two squares, one turned against the other: four atoms marked up, four marked down.")
def crown_of_eight(c):
    page(c, 0.85 * FULL, 2.6)
    p = crown()
    bonds = [(i, (i + 1) % 8) for i in range(8)]
    k = 1.75 / 235.4
    at = (2.85, 3.3)
    q = model(c, at, k, [(v, "S", 0.33) for v in p], bonds, turn=11, tilt=14, stick=3.4, fade=0.45)
    front = sorted(range(8), key=lambda i: -q[i][2])[:4]
    front.sort(key=lambda i: q[i][0])
    a, m, b = (np.array(at) + k * q[i][:2] for i in front[:3])
    c.label(((a + m) / 2) + np.array((1.35, -0.86)), r"205.9\ \mathrm{pm}", pos="center", gap=0, size="small")
    c.label((2.85, 1.0), rf"\text{{angle at each atom }}{S8_ANGLE}^\circ", pos="center", gap=0, size="small")
    c.text((2.85, 0.35), "from the side", pos="center", gap=0, size="small")
    at = (8.55, 3.5)
    pts = [np.array(at) + k * np.array((v[0], v[2])) for v in p]
    for odd in (0, 1):
        c.polygon([pts[i] for i in range(odd, 8, 2)], color=MARK if not odd else DOWN, width=1.0, dash="dashed")
    for i in range(8):
        c.segment(pts[i], pts[i - 1], color=STICK, width=2.6)
    for i, v in enumerate(pts):
        c.circle(v, 0.36 if i % 2 == 0 else 0.29, fill=SULFUR if i % 2 == 0 else tint(SULFUR, 0.35), width=0.7)
        c.text(v, "up" if i % 2 == 0 else "", pos="center", gap=0, size="small")
    c.text((8.55, 0.35), "from above", pos="center", gap=0, size="small")


@figure("i1-10-check-selenium", size=(0.8 * FULL, 1.75), kind="graph",
        alt="Two bars for selenium. One double bond 308 kilojoules for each mole, one single bond 192.")
def check_selenium(c):
    page(c, 0.8 * FULL, 1.75)
    k = 5.4 / 320
    assert say(N["Se=Se"], 308)
    for y, words, value, lines in ((3.0, "one double bond", 308, 2), (1.35, "one single bond", 192, 1)):
        c.text((0.1, y + 0.28), words, pos="right", gap=0, size="small")
        for i in range(lines):
            z = y - 0.3 + (0.1 * i - 0.05 if lines == 2 else 0)
            c.segment((0.75, z), (1.75, z), color=STICK, width=1.4)
        for q in (0.65, 1.85):
            c.circle((q, y - 0.3), 0.24, fill=el.colour("Se"), width=0.7)
            c.label((q, y - 0.3), ce("Se"), pos="center", gap=0, size="scriptsize", tick=True)
        c.polygon([(3.3, y - 0.45), (3.3 + k * value, y - 0.45), (3.3 + k * value, y + 0.4), (3.3, y + 0.4)], fill=tint(DOWN, 0.55), color=DOWN, width=0.8)
        c.label((3.3 + k * value, y), str(value), pos="right", gap=5, size="normalsize")
    c.segment((3.3, 0.55), (3.3, 3.75), width=1.0)
    c.label((3.3, 0.25), r"\text{kJ/mol}", pos="right", gap=0, size="small", color="muted")
