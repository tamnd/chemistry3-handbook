"""I1, Chapter 10, Section 3: four bonds between two oxygen atoms, ozone, the bent peroxide, its hill, and the road through catalase."""

import copy
import math

import numpy as np
from _i1_10 import ACID, BASE, DOWN, LENGTHS, MARK, OXYGEN, STICK, Axes, N, box, ce, page, say, seen, twist
from chb.figlib import FULL, figure, molecules, tint
from chb.figlib import elements as el

COLOURS = "real"   # dark mode of the site keeps them

IRON = el.colour("Fe")



def pair(c, x, y, k, d, lines, r=0.42):
    """Two oxygen atoms at the distance d, with one line for each whole pair and a dashed one for half a pair."""
    whole = int(lines)
    rows = [(0.11 * (2 * i - (math.ceil(lines) - 1)), i < whole) for i in range(math.ceil(lines))]
    for h, full in rows:
        c.segment((x, y + h), (x + k * d, y + h), color=STICK, width=1.8, dash="solid" if full else "dashed")
    for q in (x, x + k * d):
        c.circle((q, y), r, fill=OXYGEN, width=0.7)


@figure("i1-10-four-oxygen-bonds", size=(FULL, 2.7), kind="structure",
        alt="Four rows at one scale, each with two oxygen atoms. Oxygen, two pairs, 120.8 picometres. Ozone, one and a half pairs, 127.8. The superoxide ion, one and a "
            "half pairs, 135. Hydrogen peroxide, one pair, 145.2, the longest.")
def four_bonds(c):
    page(c, FULL, 2.7)
    k, x0 = 0.026, 5.2
    names = {"O2": "oxygen", "O3": "ozone", "O2^-": "superoxide", "H2O2": "peroxide"}
    c.segment((x0, 0.75), (x0, 6.0), color="muted", width=0.8, dash="dashed")
    c.segment((x0 + k * 120.8, 0.75), (x0 + k * 120.8, 6.0), color="muted", width=0.8, dash="dashed")
    c.text((x0 + k * 60, 6.4), "distance", pos="center", gap=0, size="small", color="muted")
    c.text((11.55, 6.4), "pairs in one bond", pos="center", gap=0, size="small", color="muted")
    for i, (s, (d, n)) in enumerate(LENGTHS.items()):
        y = 5.35 - 1.32 * i
        c.label((0.2, y), ce(s), pos="right", gap=0, size="normalsize")
        c.text((1.5, y), names[s], pos="right", gap=0, size="small")
        pair(c, x0, y, k, d, n)
        c.label((x0 + k * 60, y + 0.5), rf"{d:.1f}\ \mathrm{{pm}}" if d != 135 else r"135\ \mathrm{pm}", pos="center", gap=0, size="small")
        c.label((11.55, y), f"{n:g}", pos="center", gap=0, size="normalsize")


@figure("i1-10-ozone-two-drawings", size=(0.95 * FULL, 1.95), kind="structure",
        alt="Two drawings of ozone with an arrow with two heads between them: the double bond is on the right in one and on the left in the other. Beside them the measured "
            "molecule: both bonds have 127.8 picometres, and the angle is 116.8 degrees.")
def ozone(c):
    page(c, 0.95 * FULL, 1.95)
    mol = molecules.structure("structures/ozone.yaml")
    molecules.lewis(c, mol, at=(0.6, 2.35), bond=1.15)
    # the second drawing is the first one seen in a mirror: only the places of the pairs change
    other = copy.deepcopy(mol)
    other.xy = [(-x, y) for x, y in mol.xy]
    molecules.lewis(c, other, at=(6.95, 2.35), bond=1.15)
    c.arrow((3.35, 2.6), (4.25, 2.6), both=True, color="ink", width=1.2)
    c.text((3.8, 0.75), "two drawings of one molecule", pos="center", gap=0, size="small", color="muted")
    c.segment((8.0, 0.4), (8.0, 4.5), color="light", width=1.0)

    # the measured molecule
    half, k = math.radians(116.8 / 2), 0.0125
    m = np.array((10.4, 3.15))
    ends = [m + k * 127.8 * np.array((q * math.sin(half), -math.cos(half))) for q in (-1, 1)]
    for p in ends:
        for h, dash in ((-0.07, "solid"), (0.07, "dashed")):
            u = (p - m) / np.linalg.norm(p - m)
            n = h * np.array((-u[1], u[0])) * (1 if p[0] < m[0] else -1)
            c.segment(m + n, p + n, color=STICK, width=1.6, dash=dash)
    for p in (*ends, m):
        c.circle(p, 0.36, fill=OXYGEN, width=0.7)
    for q, p in zip((-1, 1), ends, strict=True):
        c.label((p + m) / 2 + np.array((q * 0.3, 0.42)), "127.8", pos="left" if q < 0 else "right", gap=0, size="small")
    c.label((10.4, 2.25), r"116.8^\circ", pos="center", gap=0, size="small")
    c.text((10.4, 0.75), "measured, in pm", pos="center", gap=0, size="small", color="muted")



def peroxide(half=113.7 / 2):
    """The four atoms H, O, O, H in pm: the two oxygen atoms on the spine, one hydrogen atom on each page."""
    a, r, d = math.radians(100.0), 96.2, 145.2
    up, out = -r * math.cos(a), r * math.sin(a)
    f = math.radians(half)
    top, low = np.array((0, d / 2, 0)), np.array((0, -d / 2, 0))
    h1 = low + np.array((-out * math.sin(f), -up, out * math.cos(f)))
    h2 = top + np.array((out * math.sin(f), up, out * math.cos(f)))
    assert abs(twist(h1, low, top, h2) - 2 * half) < 0.01
    return h1, low, top, h2


@figure("i1-10-peroxide-bent-twice", size=(0.9 * FULL, 2.6), kind="molecule-3d",
        alt="A book that stands half open. The two oxygen atoms sit on its spine, 145.2 picometres apart. One hydrogen atom lies on the left page and one on the right, 96.2 "
            "from its oxygen atom at an angle of 100 degrees. The pages stand at 114 degrees.")
def book(c):
    page(c, 0.9 * FULL, 2.6)
    at, k = np.array((4.2, 3.35)), 0.0205
    atoms = peroxide()
    turn, tilt = 14, 24
    f = math.radians(113.7 / 2)

    def put(p):
        return at + k * seen(np.array(p, float), turn, tilt)[:2]
    for q, colour in ((-1, "#E9F1F8"), (1, "#F6EEDC")):
        wide = 175
        edge = np.array((q * wide * math.sin(f), 0, wide * math.cos(f)))
        c.polygon([put((0, -118, 0)), put(edge + (0, -118, 0)), put(edge + (0, 118, 0)), put((0, 118, 0))], fill=colour, color="#8A94A3", width=0.8)
    c.segment(put((0, -118, 0)), put((0, 118, 0)), color="#5B6B7A", width=2.0)
    for i, j in ((0, 1), (1, 2), (2, 3)):
        c.segment(put(atoms[i]), put(atoms[j]), color=STICK, width=3.0)
    for i, s, r in ((1, "O", 0.4), (2, "O", 0.4), (0, "H", 0.27), (3, "H", 0.27)):
        el.atom(c, put(atoms[i]), s, r=r, show="mark")
    # the angle between the pages, seen at the lower edge
    arc = [put((70 * math.sin(t), -118, 70 * math.cos(t))) for t in np.linspace(-f, f, 25)]
    c.path(arc, color=MARK, width=1.4)
    c.label(put((0, -118, 100)), r"114^\circ", pos="center", gap=0, size="small", color=MARK)
    for i, (words, value) in enumerate((("O to O", r"145.2\ \mathrm{pm}"), ("O to H", r"96.2\ \mathrm{pm}"), ("angle at O", r"100^\circ"), ("page to page", r"114^\circ"))):
        y = 4.75 - 0.85 * i
        c.text((8.35, y), words, pos="right", gap=0, size="small")
        c.label((10.55, y), value, pos="right", gap=0, size="small", color=MARK if i == 3 else "ink")


@figure("i1-10-hill-of-peroxide", size=(0.95 * FULL, 3.3), kind="energy-profile",
        alt="Three roads from hydrogen peroxide down to water and oxygen, which lie 103 kilojoules lower. The black road climbs to 210, the blue one over a wall of steel to 62 "
            "and the red one through catalase to 12.9.")
def hill(c):
    page(c, 0.95 * FULL, 3.3)
    a = Axes(c, (1.45, 0.6, 12.5, 7.6), (0, 10), (-125, 235), [], [(v, f"{v}".replace("-", "{-}")) for v in (-100, 0, 100, 200)])
    end = -say_fall()
    for top, colour, width in ((210, "ink", 2.0), (62, BASE, 2.0), (12.9, ACID, 2.0)):
        pts = []
        for i in range(121):
            x = i / 120
            y = (1 - math.cos(math.pi * x / 0.5)) / 2 * top if x < 0.5 else end + (top - end) * (1 + math.cos(math.pi * (x - 0.5) / 0.5)) / 2
            pts.append(a(2.2 + 5.0 * x, y))
        c.path(pts, color=colour, width=width)
    c.segment(a(0.3, 0), a(2.2, 0), width=2.4)
    c.segment(a(7.2, end), a(9.7, end), width=2.4)
    c.label(a(1.2, 0), ce("H2O2"), pos="above", gap=5, size="normalsize")
    c.label(a(8.25, end), r"\mathrm{H_2O} + \tfrac{1}{2}\,\mathrm{O_2}", pos="above", gap=5, size="normalsize")
    c.arrow(a(9.5, 0), a(9.5, end), color=DOWN, width=2.0)
    c.segment(a(9.1, 0), a(9.9, 0), color="muted", width=0.8, dash="dashed")
    c.label(a(9.5, -50), "{-}103", pos="left", gap=5, size="small", color=DOWN)
    c.label(a(5.15, 208), r"210\ \text{in pure water}", pos="right", gap=2, size="small")
    c.label(a(4.7, 82), r"62\ \text{on steel}", pos="center", gap=0, size="small", color=BASE)
    c.label(a(4.7, -38), r"12.9\ \text{in catalase}", pos="center", gap=0, size="small", color=ACID)
    c.label((1.45, 7.95), r"\text{kJ for one mole of peroxide}", pos="right", gap=0, size="small")


def say_fall():
    """The fall of the Gibbs energy, as a positive number."""
    say(N["peroxide falls apart, G"], -103)
    return -N["peroxide falls apart, G"]


def drop(c, atoms, bonds, r=0.3):
    """A small molecule: atoms {name: (place, symbol, marked)}."""
    for i, j in bonds:
        c.segment(atoms[i][0], atoms[j][0], color=STICK, width=2.0)
    for p, s, marked in atoms.values():
        if s == "O":
            c.circle(p, r, fill=OXYGEN if not marked else "#F6A79E", width=0.7)
        else:
            c.circle(p, 0.62 * r, fill="white", width=0.6)


def hooh(c, x, y, marked, r=0.3):
    drop(c, {"a": ((x - 0.33, y), "O", marked), "b": ((x + 0.33, y), "O", False), "h": ((x - 0.62, y + 0.42), "H", False), "g": ((x + 0.62, y - 0.42), "H", False)},
         (("a", "b"), ("a", "h"), ("b", "g")), r)


def water(c, x, y, marked, r=0.3):
    drop(c, {"o": ((x, y), "O", marked), "h": ((x - 0.42, y - 0.3), "H", False), "g": ((x + 0.42, y - 0.3), "H", False)}, (("o", "h"), ("o", "g")), r)


@figure("i1-10-second-road-in-blood", size=(0.95 * FULL, 2.3), kind="particles",
        alt="Three pictures of the pocket with an iron atom. First, the iron atom is free and a molecule of peroxide comes. Second, the iron atom holds one oxygen atom, "
            "drawn pale, and a molecule of water leaves. A second molecule of peroxide comes. Third, the iron atom is free again, and water with the pale atom and a molecule "
            "of oxygen leave.")
def second_road(c):
    page(c, 0.95 * FULL, 2.3)
    y = 1.75
    for i, x in enumerate((1.35, 6.4, 11.45)):
        pts = [(x + 1.2 * math.cos(t), y + 0.15 + 0.95 * math.sin(t)) for t in np.linspace(math.radians(152), math.radians(388), 40)]
        c.path(pts, color="#B9A6D6", width=6.0)
        if i == 1:
            for d in (-0.07, 0.07):
                c.segment((x + d, y), (x + d, y + 0.95), color=STICK, width=1.5)
            c.circle((x, y + 0.98), 0.3, fill="#F6A79E", width=0.7)
        c.circle((x, y), 0.45, fill=IRON, width=0.7)
        c.label((x, y), r"\mathrm{Fe}", pos="center", gap=0, size="small")
        c.text((x, 0.2), ("the iron is free", "it holds one oxygen atom", "free again")[i], pos="center", gap=0, size="small")
    for x in (3.9, 8.95):
        c.arrow((x - 1.0, y), (x + 1.0, y), width=1.8)
    # step one
    hooh(c, 3.0, 4.6, True)
    c.text((3.0, 5.45), "first molecule", pos="center", gap=0, size="small", color="muted")
    c.arrow((3.2, 3.95), (3.65, 2.0), color=DOWN, width=1.3)
    water(c, 4.8, 3.9, False)
    c.arrow((4.15, 2.0), (4.55, 3.35), color=DOWN, width=1.3)
    # step two
    hooh(c, 7.75, 4.6, False)
    c.text((7.75, 5.45), "second molecule", pos="center", gap=0, size="small", color="muted")
    c.arrow((8.05, 3.95), (8.65, 2.0), color=DOWN, width=1.3)
    water(c, 9.75, 3.95, True)
    for d in (-0.06, 0.06):
        c.segment((10.95, 3.85 + d), (11.55, 3.85 + d), color=STICK, width=1.4)
    for q in (10.95, 11.55):
        c.circle((q, 3.85), 0.3, fill=OXYGEN, width=0.7)
    c.arrow((9.2, 2.0), (9.6, 3.35), color=DOWN, width=1.3)
    c.arrow((9.4, 2.0), (10.95, 3.4), color=DOWN, width=1.3)
    c.text((9.75, 4.6), "water", pos="center", gap=0, size="small", color="muted")
    c.text((4.8, 4.55), "water", pos="center", gap=0, size="small", color="muted")
    c.text((11.25, 4.6), "oxygen", pos="center", gap=0, size="small", color="muted")


@figure("i1-10-check-order-bonds", size=(0.85 * FULL, 2.1), kind="structure",
        alt="Left, the formulas of ozone, hydrogen peroxide, oxygen and the superoxide ion. Right, in another order, four bonds: 135, 120.8, 145.2 and 127.8 picometres.")
def check(c):
    page(c, 0.85 * FULL, 2.1)
    names = {"O3": "ozone", "H2O2": "hydrogen peroxide", "O2": "oxygen", "O2^-": "superoxide ion"}
    assert set(names) == set(LENGTHS)
    for i, (s, words) in enumerate(names.items()):
        y = 4.65 - 1.25 * i
        box(c, 0.1, y - 0.42, 4.9, y + 0.42)
        c.label((0.3, y), ce(s), pos="right", gap=0, size="normalsize")
        c.text((1.6, y), words, pos="right", gap=0, size="small")
    for i, d in enumerate((135.0, 120.8, 145.2, 127.8)):
        y = 4.65 - 1.25 * i
        box(c, 6.5, y - 0.42, 11.3, y + 0.42, fill=tint(OXYGEN, 0.93))
        k = 0.012
        c.segment((7.0, y), (7.0 + k * d, y), color=STICK, width=1.8)
        for q in (7.0, 7.0 + k * d):
            c.circle((q, y), 0.24, fill=OXYGEN, width=0.6)
        c.label((9.4, y), rf"{d:g}\ \mathrm{{pm}}", pos="right", gap=0, size="small")
        c.text((5.7, y), "?", pos="center", gap=0, size="normalsize", color=MARK)
