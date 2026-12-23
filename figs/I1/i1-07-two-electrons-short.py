"""I1, Chapter 7, opening and Section 1: ethane beside diborane, borax, twelve electrons for eight links, three drawings that
failed, the glass of Alfred Stock, and four species to count."""

import math

import numpy as np
from _i1_07 import (
    BRIDGE,
    DIBORANE,
    ELECTRON,
    ETHANE_LINKS,
    LINKS,
    MARK,
    SMALL,
    STICK,
    WRONG,
    box,
    ce,
    dot,
    ethane,
    letters,
    model,
    page,
    pair,
    rect,
)
from chb.figlib import FULL, figure, tint
from chb.figlib import elements as el

COLOURS = "real"   # dark mode of the site keeps them


@figure("i1-07-opening-ethane-diborane", size=(FULL, 2.4), kind="molecule-3d",
        alt="Two ball models. Left, ethane: two dark carbon atoms joined by a stick, each with three white hydrogen atoms; below it "
            "2 times 4 plus 6 times 1 is 14. Right, diborane: two boron atoms with no stick between them, two hydrogen atoms at each end, and two "
            "hydrogen atoms in the middle, one above and one below, each joined to both boron atoms; below it 2 times 3 plus 6 times 1 is 12.")
def opening(c):
    page(c, FULL, 2.4)
    k = 0.0135
    assert 2 * 4 + 6 == 14 and 2 * 3 + 6 == 12
    for x, atoms, links, s, turn, tilt, words, total in (
            (3.3, ethane(153.5, 109), ETHANE_LINKS, "C", 28, 12, "ethane", r"2\cdot 4+6\cdot 1=14"),
            (10.1, DIBORANE, LINKS, "B", 17, 26, "diborane", r"2\cdot 3+6\cdot 1=12")):
        balls = [(p, s if i < 2 else "H", 0.42 if i < 2 else 0.3) for i, p in enumerate(atoms)]
        model(c, (x, 3.85), k, balls, [(i, j, STICK, 3.4) for i, j in links], turn=turn, tilt=tilt, show="symbol", size=SMALL)
        c.text((x, 1.25), words, pos="center", gap=0)
        c.label((x, 0.55), total, pos="center", gap=0)


@figure("i1-07-three-views-borax", size=(FULL, 2.7), kind="three-views",
        alt="Left, a dish with a heap of white crystals. Middle, the ion of borax drawn flat: four boron atoms and nine oxygen atoms. The "
            "upper and the lower boron atom are joined by one oxygen atom in the middle and hold four oxygen atoms each; the left and the right one "
            "hold three. Four of the oxygen atoms carry a hydrogen atom. Right, the formula Na2[B4O5(OH)4] with 8 H2O.")
def borax(c):
    page(c, FULL, 2.7)
    # a heap of white grains in a dish
    rng = np.random.default_rng(11)
    c.path([(0.35, 2.55), (0.75, 1.75), (3.35, 1.75), (3.75, 2.55)], color="ink", width=1.4)
    grains = []
    for level, (n, half) in enumerate(((9, 1.45), (8, 1.2), (6, 0.9), (4, 0.6), (2, 0.25))):
        for i in range(n):
            grains.append((2.05 - half + 2 * half * i / max(n - 1, 1) + rng.uniform(-0.05, 0.05), 2.08 + 0.33 * level + rng.uniform(-0.04, 0.04)))
    for x, y in reversed(grains):
        t, a, b = rng.uniform(0, math.pi), 0.2, 0.145
        pts = [(x + u * a * math.cos(t) - v * b * math.sin(t), y + u * a * math.sin(t) + v * b * math.cos(t))
               for u, v in ((-1, -0.5), (-0.4, -1), (0.7, -0.9), (1, 0.3), (0.3, 1), (-0.8, 0.7))]
        c.polygon(pts, fill="#F7F8FA" if rng.random() < 0.5 else "#E7EBF0", color="muted", width=0.6)
    c.text((2.05, 0.6), "a white salt", pos="center", gap=0, size=SMALL)
    # the ion, flat
    m = (6.65, 3.95)
    b = {"up": (0, 1.05), "down": (0, -1.05), "left": (-1.72, 0), "right": (1.72, 0)}
    links = [("up", (0, 0)), ("down", (0, 0))]
    oxy = [(0, 0)]
    for side in (-1, 1):
        name = "left" if side < 0 else "right"
        for v, end in ((1, "up"), (-1, "down")):
            o = (side * 1.05, v * 0.92)
            oxy.append(o)
            links += [(name, o), (end, o)]
    ends = [("up", (0, 1.95), (0.55, 2.25)), ("down", (0, -1.95), (0.55, -2.25)), ("left", (-2.55, 0), (-2.85, 0.5)), ("right", (2.55, 0), (2.85, 0.5))]
    at = lambda p: (m[0] + p[0], m[1] + p[1])
    count = dict.fromkeys(b, 0)
    for name, o in links:
        c.segment(at(b[name]), at(o), color=STICK, width=2.0)
        count[name] += 1
    for name, o, h in ends:
        c.segment(at(b[name]), at(o), color=STICK, width=2.0)
        c.segment(at(o), at(h), color=STICK, width=1.4)
        el.atom(c, at(o), "O", r=0.24, show="none")
        el.atom(c, at(h), "H", r=0.16, show="none")
        count[name] += 1
    assert count == {"up": 4, "down": 4, "left": 3, "right": 3} and len(oxy) + len(ends) == 9
    for o in oxy:
        el.atom(c, at(o), "O", r=0.24, show="none")
    for name, p in b.items():
        el.atom(c, at(p), "B", r=0.29, show="symbol")
    c.label((6.65, 0.6), ce("[B4O5(OH)4]^2-"), pos="center", gap=0, size=SMALL)
    c.text((6.65, 1.2), "its ion", pos="center", gap=0, size=SMALL)
    c.label((11.75, 4.25), ce("Na2[B4O5(OH)4]"), pos="center", gap=0)
    c.label((11.75, 3.55), r"\cdot\;8\,\mathrm{H_2O}", pos="center", gap=0)
    c.text((11.75, 0.6), "its formula", pos="center", gap=0, size=SMALL)


def flat(c, at, k):
    """Diborane drawn flat, with all eight atoms in sight: gives back the places."""
    q = [(-1.0, 0), (1.0, 0), (0, 0.95), (0, -0.95), (-1.95, 0.95), (-1.95, -0.95), (1.95, 0.95), (1.95, -0.95)]
    return [np.array(at) + k * np.array(p) for p in q]


@figure("i1-07-twelve-for-eight", size=(FULL, 2.6), kind="structure",
        alt="Diborane drawn flat with letters. Four hydrogen atoms at the ends have a full line and two blue dots on it. Two hydrogen atoms in "
            "the middle have two broken lines each, to both boron atoms, with a question mark on each line. On the right a box with four more "
            "blue dots and the words 4 electrons for 4 links.")
def twelve(c):
    page(c, FULL, 2.6)
    p = flat(c, (4.0, 3.3), 1.55)
    used = 0
    for i, j in LINKS[:4]:
        c.segment(p[i], p[j], color=STICK, width=1.6)
        pair(c, p[i], p[j], 0.52, 0.27, 0.095)
        used += 2
    for i, j in LINKS[4:]:
        c.segment(p[i], p[j], color=MARK, width=1.6, dash="dashed")
        m = p[i] + 0.5 * (p[j] - p[i])
        c.circle(m, 0.23, fill="white", color=None)
        c.text(m, "?", pos="center", gap=0, color=MARK)
    for i, q in enumerate(p):
        el.atom(c, q, "B" if i < 2 else "H", r=0.38 if i < 2 else 0.3, show="symbol")
    left = 2 * 3 + 6 - used
    assert (used, left) == (8, 4)
    box(c, 8.5, 1.75, 13.2, 4.85)
    for i in range(left):
        dot(c, (9.6 + 0.83 * i, 4.05), 0.13)
    c.text((10.85, 3.1), "4 electrons", pos="center", gap=0)
    c.text((10.85, 2.4), "for 4 links", pos="center", gap=0)
    c.text((4.0, 0.55), "4 links with a pair: 8 electrons", pos="center", gap=0, size=SMALL)


@figure("i1-07-old-drawings-that-failed", size=(FULL, 2.45), kind="structure",
        alt="Three drawings of diborane without a bridge. Left, a line between two boron atoms and three lines to hydrogen at each: 7 lines need 14 "
            "electrons, and there are 12. Middle, the same shape with two broken lines that change place: all six H alike, but light finds two kinds. "
            "Right, two separate BH3 with a dotted gap: a few kilojoules would part them, but it takes 165.")
def old(c):
    page(c, FULL, 2.45)
    w = 4.35
    words = (("7 lines need 14 electrons.", "There are 12."), ("All six H are alike.", "Light finds two kinds."),
             ("A few kJ would part them.", "It takes 165."))
    for n in range(3):
        x = 0.1 + n * (w + 0.1)
        box(c, x, 0.1, x + w, 6.12, fill="white")
        far = 0.62 if n < 2 else 1.05
        m = (x + w / 2, 4.05)
        bs = [np.array((m[0] - far, m[1])), np.array((m[0] + far, m[1]))]
        lines = 0
        if n == 2:
            c.segment(bs[0], bs[1], color="muted", width=1.6, dash="dotted")
        else:
            c.segment(bs[0], bs[1], width=1.6)
            lines += 1
        for side, b in zip((-1, 1), bs, strict=True):
            for i, a in enumerate((90, 180, 270) if n < 2 else (110, 180, 250)):
                t = math.radians(a if side < 0 else 180 - a)
                r = 0.92 if a == 180 else 1.15
                r = 0.85 if n == 2 else r
                h = b + r * np.array((math.cos(t), math.sin(t)))
                one = n == 1 and (side, i) in ((-1, 0), (1, 2))
                c.segment(b, h, width=1.6, color=WRONG if one else "ink", dash="dashed" if one else "solid")
                if one:
                    m1 = b + 0.55 * (h - b) + np.array((0.2 * side, 0))
                    dot(c, m1, 0.075)
                letters(c, h, "H", 0.24)
                lines += 1
        for b in bs:
            letters(c, b, "B", 0.25)
        assert lines == (7 if n < 2 else 6)
        if n == 1:
            assert 2 * 5 + 2 * 1 == 12
        c.text((x + w / 2, 1.4), words[n][0], pos="center", gap=0, size=SMALL)
        c.text((x + w / 2, 0.7), words[n][1], pos="center", gap=0, size=SMALL, color=WRONG)


GLASS, SILVER = "#EAF3F8", "#A9B4C0"


def bulb(c, x, y, r, gas=0.0, liquid=0.0):
    """A round bulb on a tube that comes from above, with some pale gas or a little liquid in it."""
    rect(c, x - 0.12, y + 0.9 * r, x + 0.12, 4.75, fill=GLASS, width=0.9)
    c.circle((x, y), r, fill=tint("#B7C8A0", 1 - gas) if gas else GLASS, color="ink", width=1.1)
    c.polygon([(x - 0.11, y + 0.93 * r), (x + 0.11, y + 0.93 * r), (x + 0.11, y + 1.2 * r), (x - 0.11, y + 1.2 * r)], fill=GLASS, color=None)
    if liquid:
        a0 = math.degrees(math.acos(1 - liquid))
        pts = [(x + 0.93 * r * math.sin(math.radians(a)), y - 0.93 * r * math.cos(math.radians(a))) for a in np.linspace(-a0, a0, 30)]
        c.polygon(pts, fill="#CFE3C2", color="ink", width=0.5)


def valve(c, x):
    """A valve: a U of glass with mercury in it, and a small store below."""
    for q, width, colour in (((x - 0.32, x + 0.32), 7.5, "ink"), ((x - 0.32, x + 0.32), 5.6, GLASS)):
        c.path([(q[0], 4.9), (q[0], 3.6), (x - 0.22, 3.3), (x, 3.2), (x + 0.22, 3.3), (q[1], 3.6), (q[1], 4.9)], color=colour, width=width)
    c.path([(x - 0.32, 4.15), (x - 0.32, 3.6), (x - 0.22, 3.3), (x, 3.2), (x + 0.22, 3.3), (x + 0.32, 3.6), (x + 0.32, 4.15)], color=SILVER, width=5.2)


@figure("i1-07-stock-and-his-glass", size=(FULL, 2.5), kind="apparatus",
        alt="One long glass tube with four round bulbs that hang from it. Between the bulbs the tube dips into three bends filled with a silver "
            "liquid, marked mercury. An arrow at the right end says to the pump. A pale gas is in two of the bulbs and a little liquid in one.")
def stock(c):
    page(c, FULL, 2.5)
    rect(c, 0.9, 4.75, 11.9, 5.05, fill=GLASS, width=1.0)
    for x in (3.0, 5.9, 8.8):
        rect(c, x - 0.2, 4.7, x + 0.2, 5.1, fill="white", color=None)
        valve(c, x)
    for x, r, gas, liquid in ((1.55, 0.95, 0.55, 0), (4.45, 0.8, 0.0, 0.5), (7.35, 0.95, 0.3, 0), (10.25, 0.8, 0.0, 0)):
        bulb(c, x, 2.35, r, gas, liquid)
        c.polygon([(x - 0.11, 4.7), (x + 0.11, 4.7), (x + 0.11, 4.85), (x - 0.11, 4.85)], fill=GLASS, color=None)
    c.arrow((11.95, 4.9), (12.9, 4.9), width=1.6)
    c.text((13.3, 5.5), "to the pump", pos="left", gap=0, size=SMALL)
    c.segment((5.9, 1.75), (5.9, 3.0), color="muted", width=0.7)
    c.segment((5.9, 1.75), (6.2, 0.75), color="muted", width=0.7)
    c.text((6.2, 0.7), "mercury", pos="below", gap=1, size=SMALL)
    c.text((1.55, 0.7), "gas", pos="below", gap=1, size=SMALL)
    c.text((10.25, 0.7), "empty, for the next step", pos="below", gap=1, size=SMALL)


@figure("i1-07-check-count-other-hydrides", size=(0.95 * FULL, 2.8), kind="structure",
        alt="Four species drawn with letters and lines, with no lone pairs: CH4 and the ion BH4 minus with four lines each, B2H6 and Al2Cl6 with "
            "eight lines each, four at the ends and four over two bridges. Under each are three empty fields: outer electrons, links, electrons needed.")
def count_these(c):
    page(c, 0.95 * FULL, 2.8)
    rows = ("outer electrons", "links", "electrons needed")
    x0 = 2.75
    for r, words in enumerate(rows):
        c.text((0.05, 2.45 - 0.85 * r), words, pos="right", gap=0, size=SMALL)
    for x, middle, end, name in ((x0 + 0.95, "C", "H", "CH4"), (x0 + 3.15, "B", "H", "BH4^-")):
        m = np.array((x, 5.15))
        for d in ((0, 1), (0, -1), (1, 0), (-1, 0)):
            h = m + 0.8 * np.array(d)
            c.segment(m, h, width=1.4)
            letters(c, h, end, 0.23)
        letters(c, m, middle, 0.24)
        c.label((x - 0.12 * ("-" in name), 3.45), ce(name), pos="center", gap=0)
    for x, middle, end, name in ((x0 + 5.65, "B", "H", "B2H6"), (x0 + 8.6, "Al", "Cl", "Al2Cl6")):
        q = [(-0.55, 0), (0.55, 0), (0, 0.72), (0, -0.72), (-1.1, 0.62), (-1.1, -0.62), (1.1, 0.62), (1.1, -0.62)]
        p = [np.array((x, 5.15)) + np.array(v) for v in q]
        for i, j in LINKS:
            c.segment(p[i], p[j], width=1.4)
        for i, v in enumerate(p):
            letters(c, v, middle if i < 2 else end, 0.22 if name == "B2H6" else 0.26)
        c.label((x, 3.45), ce(name), pos="center", gap=0)
    for x, half in ((x0 + 0.95, 0.75), (x0 + 3.15, 0.75), (x0 + 5.65, 0.95), (x0 + 8.6, 0.95)):
        for r in range(3):
            rect(c, x - half, 2.13 - 0.85 * r, x + half, 2.77 - 0.85 * r, fill="white", color="muted", width=0.8)


assert BRIDGE > 119.6 and ELECTRON
