"""I3, Chapter 7, Section 3: fig:oxa-triangle, fig:oxa-clouds, fig:oxa-comes-in, fig:oxa-six-ways, fig:oxa-solvent, fig:oxa-check-side."""

import math

from _i3 import EDGE, GIFT, HYDROGEN, SHORE, bold, ce, hook, page, panel, say
from _i3_07 import BACK, DOWN, FRONT, LEFT, LETTERS, NEW, OLD, RIGHTWARD, UP, _i3_complex, built, data, slant
from _i3_complex import Mol, draw
from chb.figlib import FULL, figure, tint

DISC = "#CBD5E1"


def ball(c, p, r, word, fill, hue):
    c.circle(p, r, fill=fill, color=hue, width=1.2)
    say(c, *p, word)


def hydrogen(c, x, y, r=0.3):
    ball(c, (x, y), r, "H", tint(HYDROGEN, 0.62), HYDROGEN)


@figure("i3-07-triangle-of-three", size=(FULL, 2.1), aspect="auto", kind="mechanism",
        alt="Three stages. Before, a hydrogen molecule with 74 pm above the metal. At the top of the hill a triangle of metal and two hydrogen atoms, 94 pm apart, "
            "with three dashed lines. After, two hydrogen atoms far apart, each with a full line to the metal.")
def triangle(c):
    page(c, FULL, 2.1)
    cm = 1.35                                                           # centimetres for one angstrom
    for x, title, hh, high, state in ((2.2, "before", 0.74, 2.0, 0), (6.73, "top of the hill", 0.94, 1.5, 1), (11.3, "after", 2.28, 1.14, 2)):
        m, a, b = (x, 1.35), (x - cm * hh / 2, 1.35 + cm * high), (x + cm * hh / 2, 1.35 + cm * high)
        if state == 1:
            for p in (a, b):
                c.segment(m, p, color=NEW, width=2, dash="dashed")
            c.segment(a, b, color=OLD, width=2, dash="dashed")
        elif state == 2:
            for p in (a, b):
                c.segment(m, p, color=NEW, width=2.6)
        else:
            c.segment(a, b, color=OLD, width=2.6)
        ball(c, m, 0.42, "M", DISC, EDGE)
        for p in (a, b):
            hydrogen(c, *p)
        say(c, x, 0.45, bold(title))
        if state < 2:
            say(c, x, a[1] + 0.62, ("74 pm", "94 pm, computed")[state])
    for x in (4.4, 8.65):
        c.arrow((x - 0.5, 2.4), (x + 0.5, 2.4), color="ink", width=1.6)
    say(c, 11.26, 4.2, "two new bonds")


def lobe(c, p, way, long, wide, hue, full, sign=""):
    """One lobe of a cloud from the point p in the direction way (degrees)."""
    a = math.radians(way)
    pts = []
    for k in range(41):
        t = 2 * math.pi * k / 40
        u, v = long * (1 - math.cos(t)) / 2, wide * math.sin(t) * (0.35 + 0.65 * (1 - math.cos(t)) / 2)
        pts.append((p[0] + u * math.cos(a) - v * math.sin(a), p[1] + u * math.sin(a) + v * math.cos(a)))
    c.polygon(pts, fill=tint(hue, 0.55) if full else "white", color=hue, width=1.2)
    if sign:
        say(c, p[0] + 0.66 * long * math.cos(a), p[1] + 0.66 * long * math.sin(a), sign, size="small")


@figure("i3-07-two-clouds-at-work", size=(FULL, 2.55), aspect="auto", kind="orbital",
        alt="Two drawings. Left the full cloud between two hydrogen atoms stands above an empty lobe of the metal, and an arrow goes down. Right a full d cloud "
            "with two lobes of opposite signs points at the two hydrogen atoms, whose empty cloud has the same two signs, and an arrow goes up.")
def clouds(c):
    page(c, FULL, 2.55)
    left, right = 3.1, 9.4
    lobe(c, (left, 1.75), 90, 1.75, 0.48, OLD, False)
    lobe(c, (left, 1.75), 270, 0.75, 0.3, OLD, False)
    c.polygon([(left + 0.95 * math.cos(k * math.pi / 24), 4.35 + 0.42 * math.sin(k * math.pi / 24)) for k in range(48)], fill=tint(HYDROGEN, 0.6), color=HYDROGEN, width=1.2)
    for s in (-0.45, 0.45):
        c.circle((left + s, 4.35), 0.09, fill=EDGE, color=EDGE, width=1)
    c.circle((left, 1.75), 0.3, fill=DISC, color=EDGE, width=1.2)
    say(c, left, 1.75, "M")
    c.arrow((left + 1.15, 4.1), (left + 0.75, 2.9), color=GIFT, width=1.8)
    say(c, left, 5.4, bold("first gift: to the metal"))
    say(c, left + 1.3, 4.45, "full", pos="right")
    say(c, left + 0.75, 2.2, "empty", pos="right")
    for way, sign in ((62, "+"), (118, "−"), (242, "+"), (298, "−")):
        lobe(c, (right, 1.75), way, 1.75 if way < 180 else 1.0, 0.36, NEW, True, sign if way < 180 else "")
    for s, sign in ((1, "+"), (-1, "−")):
        lobe(c, (right + s * 0.12, 4.35), 90 - 90 * s, 0.95, 0.42, HYDROGEN, False, sign)
        c.circle((right + s * 0.32, 4.35), 0.09, fill=EDGE, color=EDGE, width=1)
    c.circle((right, 1.75), 0.3, fill=DISC, color=EDGE, width=1.2)
    say(c, right, 1.75, "M")
    c.arrow((right + 1.25, 2.95), (right + 1.25, 4.0), color=GIFT, width=1.8)
    say(c, right, 5.4, bold("second gift: to hydrogen"))
    say(c, right + 1.5, 4.45, "empty, with a star", pos="right")
    say(c, right + 1.5, 2.6, "full", pos="right")


def coming(way):
    """The molecule on its way, way from 0 (far) to 1 (arrived): the places of the atoms in angstroms, everything in the plane of y and z except
    the two phosphorus atoms on x."""
    bend = 90 * way                                                     # the angle CO-Ir-Cl closes from 180 to 90 degrees
    half, high = 0.37 + 0.77 * way ** 3, 1.14 + 1.86 * (1 - way) ** 2
    lo = math.radians(bend / 2)
    m = built("Ir", ("CO", (0, -math.cos(lo), -math.sin(lo))), ("I", (0, math.cos(lo), -math.sin(lo))), ("P", FRONT), ("P", BACK))
    m.atom("H", (0, -half, high)).atom("H", (0, half, high))
    a, b = len(m.atoms) - 2, len(m.atoms) - 1
    if way < 0.6:
        m.bonds.append((a, b))
    if way > 0.4:
        m.bonds += [(0, a), (0, b)]
    return m


@figure("i3-07-h2-comes-in", size=(FULL, 2.6), aspect="auto", kind="mechanism",
        alt="Three stages. Hydrogen high above a square. Hydrogen near the metal, a little longer, while carbon monoxide and iodide bend down. At the end two hydrogen "
            "atoms side by side, each opposite one of the two neighbours that bent, and the phosphines still opposite each other.")
def comesin(c):
    page(c, FULL, 2.6)
    for x, way, word in ((2.4, 0.0, "far away"), (6.9, 0.5, "in the triangle"), (11.2, 1.0, "arrived")):
        draw(c, (x, 3.1), coming(way), 38, 10, 0.6, LETTERS)
        say(c, x, 0.45, bold(word))
    for x in (4.65, 9.1):
        c.arrow((x - 0.35, 5.2), (x + 0.35, 5.2), color="ink", width=1.6)


WAYS = {  # six ways: kinds at up, down, left, right, front, back
    "a": ("H", "H", "CO", "I", "P", "P"), "b": ("H", "H", "CO", "P", "I", "P"), "c": ("H", "CO", "I", "H", "P", "P"),
    "d": ("H", "P", "P", "H", "CO", "I"), "e": ("H", "CO", "P", "H", "I", "P"), "f": ("H", "I", "P", "H", "CO", "P")}


def six(kinds):
    return built("Ir", *zip(kinds, (UP, DOWN, LEFT, RIGHTWARD, FRONT, BACK), strict=True))


@figure("i3-07-cis-first", size=(FULL, 3.55), aspect="auto", kind="structure",
        alt="Six octahedra with two hydrogen, two phosphorus, one carbon monoxide and one iodide. In the first two the hydrogen atoms are opposite. The third, marked "
            "with a hook, has them side by side and the phosphorus atoms opposite. In the last three hydrogen atoms and phosphorus atoms are both side by side.")
def six_ways(c):
    page(c, FULL, 3.55)
    words = {"a": "H opposite H", "b": "H opposite H", "c": "the one that forms", "d": "H opposite P, twice", "e": "H opposite P and CO", "f": "H opposite P and I"}
    for k, key in enumerate("abcdef"):
        x, y = 2.35 + 4.4 * (k % 3), 6.95 - 4.4 * (k // 3)
        if key == "c":
            c.rounded_rect(x - 2.05, y - 2.45, x + 2.05, y + 1.95, 0.12, color="#15803D", width=1.4, fill=tint("#15803D", 0.93))
        draw(c, (x, y), six(WAYS[key]), 33, 24, 0.52, LETTERS)
        say(c, x, y - 2.13, bold(words[key]) if key == "c" else words[key])


@figure("i3-07-solvent-does-little", size=(FULL, 1.9), aspect="auto", kind="graph",
        alt="Three bars with the rate constant. Benzene, measured with a magnet, 326 with an error of 42. Benzene, measured with light, 306 with an error of 40. "
            "Chlorobenzene, from earlier authors, 430 without an error.")
def solvent(c):
    page(c, FULL, 1.9)
    got = [r for r in data("solvents.csv") if r["T_K"] == "298"]
    X = lambda v: 5.0 + v * 7.4 / 500
    for v in range(0, 501, 100):
        c.segment((X(v), 1.15), (X(v), 4.5), color="light" if v else "ink", width=0.8)
        say(c, X(v), 0.82, f"${v}$")
    say(c, X(250), 0.3, "rate constant in L/(mol s)")
    for k, (r, a) in enumerate(zip(got, ("benzene, by a magnet", "benzene, by light", "chlorobenzene, earlier"), strict=True)):
        y, v = 4.0 - 1.1 * k, float(r["k_L_mol_s"])
        say(c, 4.8, y, a, pos="left")
        hue = OLD if k == 2 else NEW
        c.rounded_rect(X(0), y - 0.3, X(v), y + 0.3, 0.02, fill=tint(hue, 0.5), color=hue, width=0.9)
        if r["error"]:
            e = float(r["error"])
            c.segment((X(v - e), y), (X(v + e), y), color="ink", width=1.4)
            for u in (v - e, v + e):
                c.segment((X(u), y - 0.12), (X(u), y + 0.12), color="ink", width=1.4)
        say(c, X(v + (float(r["error"]) if r["error"] else 0)) + 0.18, y, f"${v:.0f}$", pos="right")


@figure("i3-07-check-side-by-side", size=(FULL, 2.2), aspect="auto", kind="structure",
        alt="Three octahedra A, B and C. In A the two hydrogen atoms are opposite each other. In B one is opposite carbon monoxide and one opposite iodide. "
            "In C both are opposite phosphorus.")
def check_side(c):
    page(c, FULL, 2.2)
    for k, key in enumerate("acd"):
        x = 2.35 + 4.4 * k
        draw(c, (x, 3.05), six(WAYS[key]), 33, 24, 0.58, LETTERS)
        say(c, x, 0.4, bold("ABC"[k]))
