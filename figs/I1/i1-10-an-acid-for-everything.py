"""I1, Chapter 10, Section 5: from sulfur to the acid, acid and water, the gas that sleeps, and why no d orbital is needed."""

import math
import os

import numpy as np
import yaml
from _i1_10 import (ACID, DOWN, FLUORINE, GOOD, MARK, OXYGEN, STICK, SULFUR, UP, WRONG, YELLOW, Axes, N, box, ce, cross, model, page, say, seen,
                    ten)
from chb.figlib import FULL, figure, molecules, tint

COLOURS = "real"   # dark mode of the site keeps them

WATER, HEAVY = "#CFE5F5", "#EBC77A"                    # water and the pure acid, which has no colour in truth
STEPS = [(N["S to SO2"], 296.8), (N["SO2 to SO3"], 98.9), (N["SO3 to acid"], 132.4), (N["acid to thin acid"], 95.3)]


def atom(c, x, y, r, fill, words="", color="ink", size="small"):
    c.circle((x, y), r, fill=fill, width=0.7)
    if words:
        c.label((x, y), words, pos="center", gap=0, size=size, color=color)


def cluster(c, x, y, ends, r=0.34, arm=0.72, q=0.42, words=""):
    """A sulfur atom with neighbours [(angle, colour, radius, hydrogen or not)] around it."""
    for a, *_ in ends:
        u = np.array((math.cos(math.radians(a)), math.sin(math.radians(a))))
        c.segment((x, y), np.array((x, y)) + arm * u, color=STICK, width=2.2)
    for a, hydrogen in ends:
        u = np.array((math.cos(math.radians(a)), math.sin(math.radians(a))))
        p = np.array((x, y)) + arm * u
        if hydrogen:
            h = p + 0.46 * np.array((math.cos(math.radians(a + hydrogen)), math.sin(math.radians(a + hydrogen))))
            c.segment(p, h, color=STICK, width=2.0)
            c.circle(h, 0.17, fill="white", width=0.6)
        c.circle(p, r, fill=OXYGEN, width=0.7)
    atom(c, x, y, q, SULFUR, words, ACID)


@figure("i1-10-road-of-the-acid", size=(FULL, 1.95), kind="particles",
        alt="Four particles in a row with three arrows. A sulfur atom of the element with the number 0, sulfur dioxide with plus 4, sulfur trioxide with plus 6, sulfuric "
            "acid with plus 6. On the arrows: with oxygen 296.8, with half an oxygen molecule 98.9, with water 132.4 kilojoules.")
def road(c):
    page(c, FULL, 1.95)
    y = 2.75
    xs = (0.95, 4.55, 8.1, 11.95)
    atom(c, xs[0], y, 0.42, SULFUR, "0", ACID)
    cluster(c, xs[1], y, [(-32, 0), (212, 0)], words=r"{+}4")
    cluster(c, xs[2], y, [(90, 0), (-30, 0), (210, 0)], words=r"{+}6")
    cluster(c, xs[3], y, [(60, 0), (120, 0), (-38, 75), (218, -75)], words=r"{+}6")
    for x, s in zip(xs, ("S", "SO2", "SO3", "H2SO4"), strict=True):
        c.label((x, 0.95), ce(s), pos="center", gap=0, size="normalsize")
    for x0, x1, more, (value, printed) in zip(xs, xs[1:], (r"\mathrm{O_2}", r"\tfrac{1}{2}\,\mathrm{O_2}", r"\mathrm{H_2O}"), STEPS, strict=False):
        a, b = x0 + 1.12 if x0 > 1 else x0 + 0.62, x1 - 1.15
        c.arrow((a, y), (b, y), color=DOWN, width=2.0)
        c.label(((a + b) / 2, y + 0.32), "+" + more, pos="center", gap=0, size="small")
        c.label(((a + b) / 2, y - 0.35), rf"{say(-value, printed, 1)}", pos="center", gap=0, size="small", color=DOWN)
        c.text(((a + b) / 2, y - 0.75), "kJ", pos="center", gap=0, size="small", color=DOWN)
    c.text((0.1, 0.3), "red: oxidation number of sulfur", pos="right", gap=0, size="small", color=ACID)
    c.text((13.35, 0.3), "brown: heat that leaves", pos="left", gap=0, size="small", color=DOWN)


@figure("i1-10-heat-staircase", size=(0.95 * FULL, 3.2), kind="energy-profile",
        alt="A staircase that goes down to the right. From sulfur 296.8 kilojoules down to sulfur dioxide, 98.9 to the trioxide, 132.4 to the pure acid and 95.3 to the thin "
            "acid. The sums are 0, minus 296.8, minus 395.7, minus 528.1 and minus 623.4.")
def staircase(c):
    page(c, 0.95 * FULL, 3.2)
    k, top, wide = 0.0098, 7.1, 1.72
    names = ("S", "SO2", "SO3", "H2SO4", None)
    total, printed_total, x = 0.0, 0.0, 1.55
    c.arrow((0.55, top), (0.55, top - 6.4), color="ink", width=1.0)
    c.label((0.75, 0.3), r"\Delta H\ \text{in kJ for one mole of sulfur}", pos="right", gap=0, size="small")
    for i, s in enumerate(names):
        y = top + k * total
        c.segment((x, y), (x + wide, y), width=2.6)
        if s:
            c.label((x + wide / 2, y + 0.32), ce(s), pos="center", gap=0, size="normalsize")
        else:
            c.text((x + wide / 2, y - 0.75), "thin acid", pos="center", gap=0, size="normalsize")
        c.label((x + wide / 2, y - 0.3), say(total, round(printed_total, 1), 1, 0.16).replace("-", "{-}") if i else "0", pos="center", gap=0, size="small", color="muted")
        if i < 4:
            value, printed = STEPS[i]
            low = top + k * (total + value)
            c.arrow((x + wide + 0.28, y), (x + wide + 0.28, low), color=DOWN, width=2.4)
            c.label((x + wide + 0.42, (y + low) / 2 + (0.1 if i else 0.3)), say(-value, printed, 1), pos="right", gap=0, size="small", color=DOWN)
            total += value
            printed_total -= printed
        x += wide + 0.56


# The country chapter on sulfur, U.S. Geological Survey, in million tonnes for 2024. The rest of the list is summed.
WORLD = (("China", 19), ("United States", 8.2), ("Russia", 7.5), ("Saudi Arabia", 7.5), ("United Arab Emirates", 6.0), ("Kazakhstan", 5.1), ("Canada", 5.0),
         ("India", 3.7), ("Japan", 3.1), ("Korea", 3.1), ("Qatar", 3.1))
OTHERS = (2.0, 1.3, 1.3, 1.1, 0.9, 0.9, 6.4)


@figure("i1-10-acid-of-the-world", size=(0.9 * FULL, 3.25), kind="graph",
        alt="Bars of the sulfur that countries produced in 2024, in million tonnes. China 19, the United States 8.2, Russia and Saudi Arabia 7.5 each, the United Arab Emirates "
            "6.0, Kazakhstan 5.1, Canada 5.0, India 3.7, Japan, Korea and Qatar 3.1 each, all others 13.9.")
def world(c):
    page(c, 0.9 * FULL, 3.25)
    rows = [*WORLD, ("all others", sum(OTHERS))]
    assert abs(sum(v for _, v in rows) - 85) < 0.5
    k, x0 = 0.36, 4.3
    for i, (name, v) in enumerate(rows):
        y = 7.55 - 0.6 * i - (0.12 if name == "all others" else 0)
        rest = name == "all others"
        c.text((x0 - 0.15, y), name, pos="left", gap=0, size="small", color="muted" if rest else "ink")
        c.polygon([(x0, y - 0.2), (x0 + k * v, y - 0.2), (x0 + k * v, y + 0.2), (x0, y + 0.2)], fill="#D5D9DE" if rest else YELLOW, color="ink", width=0.6)
        c.label((x0 + k * v + 0.12, y), f"{v:.1f}" if v != 19 else "19", pos="right", gap=0, size="small")
    c.segment((x0, 7.95), (x0, 0.55), width=1.0)
    c.text((x0, 0.22), "million tonnes of sulfur in 2024", pos="right", gap=0, size="small")


@figure("i1-10-sulfate-in-a-detergent", size=(0.95 * FULL, 2.2), kind="structure",
        alt="Left, the sulfate ion, a sulfur atom between four oxygen atoms with two charges. Right, the dodecyl sulfate ion: the same head with one charge, and one of its "
            "oxygen atoms carries a zigzag chain of twelve carbon atoms.")
def detergent(c):
    page(c, 0.95 * FULL, 2.2)
    molecules.lewis(c, molecules.structure("structures/sulfate.yaml"), at=(2.0 - 0.92, 3.35))
    c.text((2.0, 0.85), "sulfate ion", pos="center", gap=0, size="small")
    c.text((2.0, 0.35), "two charges, no tail", pos="center", gap=0, size="small", color="muted")
    c.segment((4.05, 0.4), (4.05, 5.2), color="light", width=1.0)
    d = molecules.skeletal(c, molecules.structure("structures/dodecyl-sulfate.yaml"), at=(4.85, 3.1), bond=0.62)
    left, right = d.at[0], d.at[11]
    c.arrow((left[0], 2.25), (right[0], 2.25), color=MARK, width=1.1, both=True)
    c.text(((left[0] + right[0]) / 2, 1.85), "tail, avoids water", pos="center", gap=0, size="small", color=MARK)
    head = d.at[13]
    c.text((head[0], 1.85), "head", pos="center", gap=0, size="small", color=ACID)
    c.text((8.4, 0.85), "dodecyl sulfate ion", pos="center", gap=0, size="small")
    c.text((8.4, 0.35), "one charge and a tail", pos="center", gap=0, size="small", color="muted")


@figure("i1-10-acid-into-water", size=(FULL, 2.75), kind="drawing",
        alt="Two glasses. Left, a large glass of cold water: a little heavy acid sinks through it, and small arrows show the heat spreading. Right, crossed out: a little water "
            "lies on heavy acid, bubbles of steam form between them and drops fly up.")
def into_water(c):
    page(c, FULL, 2.75)

    def glass(x, low, high, w):
        c.path([(x - w, high), (x - w, low + 0.15), (x - w + 0.15, low), (x + w - 0.15, low), (x + w, low + 0.15), (x + w, high)], color="#5B6B7A", width=1.8)
    # left: much water, a thread of acid that sinks and breaks up
    x = 3.1
    c.polygon([(x - 1.9, 1.35), (x + 1.9, 1.35), (x + 2.05, 1.5), (x + 2.05, 4.3), (x - 2.05, 4.3), (x - 2.05, 1.5)], fill=WATER, color=None)
    c.path([(x - 0.11, 4.3), (x + 0.11, 4.3), (x + 0.16, 3.4), (x + 0.3, 2.6), (x + 0.12, 1.9), (x - 0.12, 1.9), (x - 0.02, 2.6), (x - 0.1, 3.4)], color=None, closed=True, fill=HEAVY)
    for u, v, r in ((-0.35, 2.0, 0.13), (0.5, 1.75, 0.12), (-0.05, 1.6, 0.1), (0.62, 2.5, 0.09)):
        c.circle((x + u, v), r, fill=HEAVY, color=None)
    for u, v, a in ((-0.55, 2.7, 165), (0.75, 3.05, 15), (-0.65, 1.95, 190), (0.95, 2.0, -5)):
        d = np.array((math.cos(math.radians(a)), math.sin(math.radians(a))))
        c.arrow(np.array((x + u, v)), np.array((x + u, v)) + 0.72 * d, color=DOWN, width=1.4)
    glass(x, 1.35, 5.0, 2.05)
    c.circle((x, 4.85), 0.13, fill=HEAVY, color="#8C6D2F", width=0.6)
    c.text((x, 5.45), "a little acid", pos="center", gap=0, size="small")
    c.text((x, 0.9), "much cold water: the heat spreads", pos="center", gap=0, size="small", color=GOOD)
    c.text((x, 0.35), "trained people, in a laboratory", pos="center", gap=0, size="small", color="muted")
    c.segment((6.73, 0.3), (6.73, 6.6), color="light", width=1.0)
    # right: the water stays on top and boils there
    x = 10.1
    c.polygon([(x - 1.9, 1.35), (x + 1.9, 1.35), (x + 2.05, 1.5), (x + 2.05, 3.55), (x - 2.05, 3.55), (x - 2.05, 1.5)], fill=HEAVY, color=None)
    c.polygon([(x - 2.05, 3.55), (x + 2.05, 3.55), (x + 2.05, 4.0), (x - 2.05, 4.0)], fill=WATER, color=None)
    for i in range(11):
        c.circle((x - 1.8 + 0.36 * i, 3.62 + 0.13 * (i * 5 % 4) / 1.5), 0.09 + 0.03 * (i * 7 % 3), fill="white", color="#5B6B7A", width=0.6)
    for u, v, r in ((-1.5, 4.7, 0.1), (-0.8, 5.4, 0.12), (-0.2, 4.6, 0.09), (0.35, 5.7, 0.11), (0.9, 4.9, 0.12), (1.55, 5.5, 0.1), (2.3, 5.9, 0.1), (-2.3, 5.8, 0.09)):
        c.circle((x + u, v), r, fill=HEAVY, color="#8C6D2F", width=0.6)
        c.segment((x + 0.93 * u, v - 0.5), (x + 0.98 * u, v - 0.2), color="muted", width=0.9)
    glass(x, 1.35, 5.0, 2.05)
    cross(c, x - 2.35, 1.2, x + 2.35, 6.1)
    c.text((x, 0.9), "water on acid: it boils on top", pos="center", gap=0, size="small", color=WRONG)
    c.text((x, 0.35), "never", pos="center", gap=0, size="small", color=WRONG)


ROOM = 110.0                                           # half the way from one fluorine atom to the next in SF6, pm


def fluorides():
    """The two molecules in pm, (place, symbol), with the sulfur atom at (0, 0, 0). The lone pair of SF4 points to the right."""
    out = []
    for name in ("sulfur-hexafluoride", "sulfur-tetrafluoride"):
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "structures", name + ".yaml"), encoding="utf-8") as f:
            p = 100 * np.array(yaml.safe_load(f)["space"]["xyz"], float)
        p = p - p[1]
        if name == "sulfur-tetrafluoride":
            p = p[:, [1, 0, 2]]
        out.append([(q, "S" if i == 1 else "F") for i, q in enumerate(p)])
    return out


@figure("i1-10-octahedron-that-sleeps", size=(0.95 * FULL, 3.55), kind="molecule-3d",
        alt="Left, sulfur hexafluoride as balls and sticks with 156.1 picometres for each bond, and below as large spheres that touch and hide the sulfur atom. Right, sulfur "
            "tetrafluoride with 164.6 and 154.5 picometres and a lone pair on the open side, and below as spheres with the sulfur atom in plain sight.")
def octahedron(c):
    page(c, 0.95 * FULL, 3.55)
    six, four = fluorides()
    assert abs(np.linalg.norm(six[0][0]) - 156.1) < 0.1 and abs(np.linalg.norm(six[0][0] - six[2][0]) / 2 - ROOM) < 1
    long, short = np.linalg.norm(four[0][0]), np.linalg.norm(four[3][0])
    assert abs(long - 164.6) < 0.1 and abs(short - 154.5) < 0.1
    turn, tilt = -28, 16
    for x, atoms in ((3.1, six), (9.7, four)):
        y, k = 6.75, 0.0083
        if atoms is four:
            c.polygon([(x + 0.72 + 0.55 * math.cos(t), y + 0.3 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 40)], fill=tint(MARK, 0.7), color=MARK, width=0.8)
            c.text((x + 1.45, y), "lone pair", pos="right", gap=0, size="small", color=MARK)
        model(c, (x, y), k, [(p, s, 0.27 if s == "S" else 0.21) for p, s in atoms], [(1, i) for i in range(len(atoms)) if i != 1], turn, tilt, 2.4,
              colours={i: SULFUR if s == "S" else FLUORINE for i, (_, s) in enumerate(atoms)})
        model(c, (x, 2.75), 0.0078, [(p, s, 0.0078 * (ROOM if s == "F" else 105)) for p, s in atoms], (), turn, tilt,
              colours={i: SULFUR if s == "S" else FLUORINE for i, (_, s) in enumerate(atoms)})
    c.label((4.75, 7.6), r"156.1\ \mathrm{pm}", pos="center", gap=0, size="small")
    c.text((4.75, 7.15), "all six", pos="center", gap=0, size="small", color="muted")
    c.label((9.95, 7.95), rf"{long:.1f}\ \mathrm{{pm}}", pos="right", gap=0, size="small")
    p = 6.75 + 0.0083 * seen(four[3][0], turn, tilt)[1]
    c.label((8.05, p + 0.55), rf"{short:.1f}\ \mathrm{{pm}}", pos="center", gap=0, size="small")
    c.segment((6.4, 0.3), (6.4, 8.6), color="light", width=1.0)
    c.arrow((12.3, 2.75), (11.0, 2.75), color=MARK, width=2.0)
    c.text((11.75, 3.15), "open side", pos="center", gap=0, size="small", color=MARK)
    c.label((3.1, 0.35), r"\mathrm{SF_6}\text{: closed}", pos="center", gap=0, size="normalsize")
    c.label((9.7, 0.35), r"\mathrm{SF_4}\text{: open}", pos="center", gap=0, size="normalsize")


@figure("i1-10-gas-with-a-long-life", size=(0.95 * FULL, 3.0), kind="graph",
        alt="A graph with two scales in powers of ten: years in the air to the right, warming against carbon dioxide upward. Methane at 10 years and about 28, nitrous oxide beyond "
            "100 years at 273, sulfur hexafluoride beyond 1,000 years at 23,500. Arrows to the right mean: more than this.")
def long_life(c):
    page(c, 0.95 * FULL, 3.0)
    a = Axes(c, (1.9, 1.05, 12.3, 6.9), (3, 1e4), (1, 1e5), [(10 ** k, ten(k)) for k in range(1, 5)], [(10 ** k, ten(k)) for k in range(6)], xlog=True, ylog=True)
    for years, warm, s, words, more in ((10, math.sqrt(27 * 30), "CH4", "27 to 30", False), (100, 273, "N2O", "273", True), (1000, 23500, "SF6", "23,500", True)):
        p = a(years, warm)
        if more:
            c.arrow(p, (p[0] + 1.35, p[1]), color=ACID if s == "SF6" else "muted", width=1.8)
        c.circle(p, 0.15, fill=ACID if s == "SF6" else "#6B7280", width=0.7)
        c.label((p[0] - 0.3, p[1] + 0.05) if s != "CH4" else (p[0] + 0.3, p[1]), rf"{ce(s)}\text{{: }}\text{{{words}}}", pos="left" if s != "CH4" else "right", gap=0, size="normalsize")
    c.label((1.9, 7.2), r"\text{one kilogram warms like this many kilograms of }\mathrm{CO_2}", pos="right", gap=0, size="small")
    c.text((12.3, 0.25), "years in the air, arrow: more than this", pos="left", gap=0, size="small")


def boxes(c, x, y, n, words, colour, full=True, w=0.62):
    for i in range(n):
        c.polygon([(x + i * w, y), (x + (i + 1) * w, y), (x + (i + 1) * w, y + w), (x + i * w, y + w)], fill=colour, color="ink", width=0.9)
        if full:
            for q, up in ((-0.11, True), (0.11, False)):
                u = x + (i + 0.5) * w + q
                c.arrow((u, y + (0.12 if up else w - 0.12)), (u, y + (w - 0.12 if up else 0.12)), width=1.1)
    c.label((x + n * w / 2, y - 0.28), words, pos="center", gap=0, size="small")


def two_dots(c, x, y, a, r=0.07, gap=0.11, color="ink"):
    u = np.array((-math.sin(math.radians(a)), math.cos(math.radians(a))))
    for q in (-1, 1):
        c.circle(np.array((x, y)) + q * gap * u, r, n=16, fill=color, color=None)


@figure("i1-10-d-orbitals-retired", size=(FULL, 2.8), kind="orbital",
        alt="Left, the old story: one box 3s, three boxes 3p and, higher up, two boxes 3d, each with two electrons. Right, the new one: sulfur with six fluorine atoms round it, "
            "four pairs of electrons in one ring that all bonds share, and two pairs outside on fluorine atoms.")
def retired(c):
    page(c, FULL, 2.8)
    c.text((3.2, 6.65), "the old story", pos="center", gap=0, size="normalsize", color=WRONG)
    c.text((10.1, 6.65), "the new one", pos="center", gap=0, size="normalsize", color=GOOD)
    boxes(c, 0.9, 1.75, 1, r"3\mathrm{s}", "white")
    boxes(c, 2.2, 2.9, 3, r"3\mathrm{p}", "white")
    boxes(c, 4.5, 4.75, 2, r"3\mathrm{d}", tint(WRONG, 0.75))
    c.arrow((0.35, 1.3), (0.35, 5.7), color="muted", width=1.0)
    c.text((0.5, 5.6), "energy", pos="right", gap=0, size="small", color="muted")
    c.text((3.2, 0.75), "six pairs in six orbitals", pos="center", gap=0, size="small")
    c.text((3.2, 0.3), "3d lies too high for this", pos="center", gap=0, size="small", color=WRONG)
    c.segment((6.6, 0.3), (6.6, 6.7), color="light", width=1.0)
    x, y = 10.1, 3.75
    c.circle((x, y), 1.22, fill=tint(MARK, 0.78), color=MARK, width=1.0)
    for i in range(6):
        a = 30 + 60 * i
        u = np.array((math.cos(math.radians(a)), math.sin(math.radians(a))))
        c.segment((x, y), np.array((x, y)) + 1.75 * u, color=STICK, width=1.6)
        p = np.array((x, y)) + 1.75 * u
        atom(c, p[0], p[1], 0.38, FLUORINE, r"\mathrm{F}")
        if i in (0, 3):
            q = np.array((x, y)) + 2.36 * u
            two_dots(c, q[0], q[1], a, color=ACID)
    for a in (0, 90, 180, 270):
        u = np.array((math.cos(math.radians(a)), math.sin(math.radians(a))))
        q = np.array((x, y)) + 0.85 * u
        two_dots(c, q[0], q[1], a, color=MARK)
    atom(c, x, y, 0.44, SULFUR, r"\mathrm{S}")
    c.text((x, 0.75), "four pairs for six bonds", pos="center", gap=0, size="small", color=MARK)
    c.text((x, 0.3), "two pairs outside on fluorine", pos="center", gap=0, size="small", color=ACID)


@figure("i1-10-misconception-d-orbitals", size=(0.95 * FULL, 2.75), kind="structure",
        alt="Left, crossed out: a sulfur atom with an extra shelf marked 3d that holds two pairs. Right, to scale: four fluorine atoms round a sulfur atom touch each other, and "
            "round an oxygen atom they lie partly on top of each other.")
def misconception(c):
    page(c, 0.95 * FULL, 2.75)
    x, y = 1.95, 2.55
    atom(c, x, y, 0.75, SULFUR, r"\mathrm{S}", size="normalsize")
    boxes(c, x - 0.62, 4.75, 2, r"3\mathrm{d}", tint(WRONG, 0.75))
    c.segment((x - 0.95, 4.72), (x + 0.95, 4.72), width=2.4)
    for q in (-0.85, 0.85):
        c.segment((x + q, 4.72), (x + 0.6 * q, 3.2), color="muted", width=1.4)
    cross(c, 0.4, 1.5, 3.5, 5.7)
    c.text((x, 0.85), "an extra shelf?", pos="center", gap=0, size="small", color=WRONG)
    c.text((x, 6.4), "wrong", pos="center", gap=0, size="normalsize", color=WRONG)
    c.segment((3.95, 0.3), (3.95, 6.7), color="light", width=1.0)
    k = 0.0076
    for x, bond, s, r, fill, words, colour in ((6.25, 156.1, "S", 105, SULFUR, "at sulfur they touch", GOOD), (10.55, 140.0, "O", 66, OXYGEN, "at oxygen they overlap", WRONG)):
        y = 3.55
        places = [np.array((x, y)) + k * bond * np.array(d) for d in ((0, 1), (1, 0), (0, -1), (-1, 0))]
        for p in places:
            c.circle(p, k * ROOM, fill=tint(FLUORINE, 0.35), color="ink", width=0.7)
        if s == "O":
            assert bond * math.sqrt(2) < 2 * ROOM - 15
            for i in range(4):
                a, b = places[i], places[(i + 1) % 4]
                m, d = (a + b) / 2, np.linalg.norm(a - b)
                half, u = math.acos(d / 2 / (k * ROOM)), (b - a) / d
                w = np.array((-u[1], u[0]))
                pts = [a + k * ROOM * (math.cos(t) * u + math.sin(t) * w) for t in np.linspace(-half, half, 16)]
                pts += [b + k * ROOM * (-math.cos(t) * u + math.sin(t) * w) for t in np.linspace(half, -half, 16)]
                c.polygon(pts, fill=WRONG, color="ink", width=0.6)
                assert np.linalg.norm(m - (x, y)) > 0
        c.circle((x, y), 0.3, fill=fill, color="ink", width=0.8)
        c.label((x, y), rf"\mathrm{{{s}}}", pos="center", gap=0, size="small", color="white" if s == "O" else "ink")
        for p in places:
            c.label(p, r"\mathrm{F}", pos="center", gap=0, size="small")
        c.text((x, 0.85), words, pos="center", gap=0, size="small", color=colour)
        c.label((x, 0.35), rf"{bond:.0f}\ \mathrm{{pm}}", pos="center", gap=0, size="small", color="muted")
    c.text((8.4, 6.4), "better: is there room?", pos="center", gap=0, size="normalsize", color=GOOD)


@figure("i1-10-check-why-sleeps", size=(0.85 * FULL, 1.75), kind="drawing",
        alt="Four numbered statements. 1: Its six fluorine atoms leave no gap. 2: It lies below its products with water. 3: SF4 has a lone pair and an open side. 4: Sulfur has the "
            "number plus 6.")
def check(c):
    page(c, 0.85 * FULL, 1.75)
    rows = (r"\text{Its six fluorine atoms leave no gap.}", r"\text{It lies below its products with water.}",
            r"\mathrm{SF_4}\text{ has a lone pair and an open side.}", r"\text{Sulfur has the number }{+}6.")
    for i, words in enumerate(rows):
        y = 3.85 - 1.05 * i
        box(c, 0.6, y - 0.42, 10.8, y + 0.42)
        c.circle((1.2, y), 0.28, fill="white", color=UP, width=1.2)
        c.label((1.2, y), str(i + 1), pos="center", gap=0, size="small", color=UP)
        c.label((1.85, y), words, pos="right", gap=0, size="normalsize")
