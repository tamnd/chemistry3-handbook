"""I1, Chapter 8, problems and summary: four solids and their gases, silicates to read, a hut, two pipes, a cage, three wrong
drawings, and the group on one page."""

import math

import numpy as np
from _i1_08 import (
    DOWN,
    HEAT,
    MARK,
    NUMBER,
    R3,
    STICK,
    UP,
    box,
    cage,
    ce,
    double,
    near,
    net,
    page,
    rect,
    ring,
    say,
    shared,
    sheet,
    tri,
    triatomic,
)

from chb.figlib import FULL, figure, ptable, tint
from chb.figlib import elements as el
from chb.figlib import physics as ph

COLOURS = "real"   # dark mode of the site keeps them

DARK, TIN, LEAD, SI = el.colour("C"), el.colour("Sn"), el.colour("Pb"), el.colour("Si")


@figure("i1-08-problem-carbon-dioxide-ice", size=(0.9 * FULL, 2.4), kind="energy-profile",
        alt="Four steps up on one scale from a solid to its gas, for one mole. Dry ice to molecules of carbon dioxide 25 kJ/mol, quartz to molecules of silicon "
            "dioxide 589, diamond to carbon atoms 715, white tin to tin atoms 302.")
def four_steps(c):
    page(c, 0.9 * FULL, 2.4)
    k, low = 0.0053, 1.1
    steps = (("dry ice", 25.2, 25, ce("CO2")), ("quartz", NUMBER["SiO2 gas over quartz"], 589, ce("SiO2")),
             ("diamond", HEAT["C(g)"] - HEAT["C(cr diamond)"], 715, ce("C")), ("white tin", HEAT["Sn(g)"], 302, ce("Sn")))
    for i, (words, e, printed, gas) in enumerate(steps):
        x = 0.1 + 3.02 * i
        c.segment((x, low), (x + 1.5, low), width=1.8)
        c.segment((x + 1.2, low + k * e), (x + 2.6, low + k * e), width=1.8)
        c.text((x + 0.75, low), words, pos="below", gap=5, size="footnotesize")
        c.label((x + 1.95, low + k * e), gas, pos="above", gap=5, size="footnotesize")
        if i:
            c.arrow((x + 1.35, low), (x + 1.35, low + k * e), color=UP, width=2.4)
            c.label((x + 1.35, low + 0.5 * k * e), say(e, printed, 0, 0.6), pos="right", gap=5, color=UP, size="footnotesize")
        else:
            c.label((x + 1.1, low + k * e), say(e, printed, 0, 0.6), pos="above", gap=4, color=UP, size="footnotesize")
    c.text((0.1, 5.65), "kJ/mol", pos="right", gap=0, size="footnotesize")


@figure("i1-08-problem-unknown-mineral", size=(0.8 * FULL, 2.9), kind="crystal",
        alt="A crystal from above: six rings, each of four triangles that share corners, with a dot in each triangle. Between the rings lie balls marked M. "
            "There are as many balls as triangles.")
def unknown(c):
    page(c, 0.8 * FULL, 2.9)
    s, cell = 1.2, 3.5
    x0, y0 = 1.85, 1.9
    triangles = balls = 0
    for i in range(3):
        for j in range(2):
            at = (x0 + cell * i, y0 + cell * j)
            four = ring(4, at, s, 90)
            assert shared(four, s) == [2] * 4
            for m, a in four:
                tri(c, m, a, s)
                triangles += 1
            for u, v in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
                p = (at[0] + 1.23 * u, at[1] + 1.23 * v)
                c.circle(p, 0.27, fill="#C9B7DE", width=0.7)
                c.label(p, r"\mathrm{M}", pos="center", gap=0, size="footnotesize")
                balls += 1
    assert triangles == balls == 24


def dots(c, p, d, n=3, gap=0.17):
    for i in range(n):
        c.circle((p[0] + d[0] * gap * (i + 1), p[1] + d[1] * gap * (i + 1)), 0.035, fill="ink", width=0.2)


@figure("i1-08-problem-five-silicates", size=(FULL, 2.9), kind="crystal",
        alt="Five patterns of triangles with dots. A: a wide net in which each triangle shares three corners, with points at all its edges. B: one triangle. C: "
            "two triangles that share a corner. D: three triangles in a ring. E: two rows of triangles that share corners across, with points at both ends.")
def five(c):
    page(c, FULL, 2.9)
    s = 0.95
    net_ = sheet(6, 3, (0.7, 2.4), s)
    for m, a in net_:
        tri(c, m, a, s)
    x1 = 0.7 + 6 * s
    for y in (2.4 + 0.3, 2.4 + s * R3, 2.4 + 2 * s * R3):
        dots(c, (x1 + 0.1, y), (1, 0))
        dots(c, (0.6, y), (-1, 0))
    for x in (0.7 + 1.5 * s, 0.7 + 4.5 * s):
        dots(c, (x, 2.4 + 2 * s * R3 + s * R3 / 2 + 0.05), (0, 1))
        dots(c, (x, 2.35 - s * R3 / 2), (0, -1))
    tri(c, (8.5, 5.4), 90, s)
    for sign in (-1, 1):
        tri(c, (11.6 + sign * s / R3, 5.6), 0 if sign < 0 else 180, s)
    for m, a in ring(3, (8.3, 2.35), 0.85):
        tri(c, m, a, 0.85)
    two = double(4, (10.15, 1.8), 0.66)
    for m, a in two:
        tri(c, m, a, 0.66, dots=0.06)
    count = shared(double(12, (0, 0), 1.0))
    assert set(count[2:-2]) >= {2, 3} and set(shared(sheet(9, 5))) == {1, 2, 3}
    for y in (1.8, 1.8 + 0.66 * R3):
        dots(c, (12.85, y), (1, 0))
        dots(c, (10.1, y), (-1, 0))
    for x, y, name in ((3.55, 0.3, "A"), (8.5, 4.4, "B"), (11.6, 4.4, "C"), (8.3, 0.3, "D"), (11.47, 0.3, "E")):
        c.label((x, y), rf"\mathrm{{{name}}}", pos="center", gap=0)


HUT = (-4, -10, -19, -27, -32, -35, -37, -38, -33, -24, -12, -5)


@figure("i1-08-problem-tin-in-antarctica", size=(0.9 * FULL, 2.6), kind="graph",
        alt="The temperature in a hut over the twelve months of an invented year. The warmest month is January with minus 4 degrees Celsius. From May to "
            "September the curve lies between minus 30 and minus 40. A broken line at 13.2 degrees lies far above the whole curve.")
def hut(c):
    assert max(HUT) == -4 and all(-40 <= t <= -30 for t in HUT[4:9]) and all(t > -30 for t in (*HUT[:4], *HUT[9:]))
    page(c, 0.9 * FULL, 2.6)
    f = ph.Frame(c, (0.5, 12.5), (-45, 20), box=(1.35, 0.85, 11.7, 5.95))
    f.axes("", "", "", "", xticks=range(1, 13), yticks=(-40, -30, -20, -10, 0, 10, 20), over=0.15)
    c.label((1.1, 6.35), r"\text{temperature}\ (\text{°C})", pos="right", gap=0, size="footnotesize")
    c.text((11.7, 0.12), "month", pos="left", gap=0, size="footnotesize")
    c.segment(f(0.5, 13.2), f(12.5, 13.2), dash="dashed", color=MARK, width=1.4)
    c.label(f(12.4, 13.2), r"13.2\ \text{°C}", pos="below left", gap=4, size="footnotesize", color=MARK)
    c.path([f(m + 1, t) for m, t in enumerate(HUT)], color=DOWN, width=2.0)
    for m, t in enumerate(HUT):
        c.circle(f(m + 1, t), 0.075, fill=DOWN, width=0.4)


@figure("i1-08-problem-water-pipe", size=(FULL, 2.0), kind="drawing",
        alt="Two lead pipes cut open along their length, with water in them. Left, soft water: the wall is bare, and many grey dots of dissolved lead are in "
            "the water. Right, hard water: a pale crust lies on the wall, and only a few grey dots are in the water.")
def two_pipes(c):
    page(c, FULL, 2.0)
    rng = np.random.default_rng(5)
    for x, words, crust, n in ((0.1, "soft water", False, 34), (6.95, "hard water", True, 2)):
        long = 6.35
        rect(c, x, 1.0, x + long, 4.9, fill=LEAD, width=1.1)
        rect(c, x, 1.6, x + long, 4.3, fill="#D6EAF4", width=0.8)
        inner = 0.12
        if crust:
            xs = np.linspace(0, long, 40)
            for y, side in ((1.6, 1), (4.3, -1)):
                edge = [(x + a, y + side * (0.3 + 0.07 * math.sin(2.1 * a + side) + 0.04 * math.sin(7 * a))) for a in xs]
                c.polygon([(x, y), *edge, (x + long, y)], fill="#EFE6D2", width=0.8)
            inner = 0.55
        placed = []
        while len(placed) < n:
            p = (x + 0.25 + (long - 0.5) * rng.random(), 1.6 + inner + 0.12 + (2.7 - 2 * inner - 0.24) * rng.random())
            if all(math.dist(p, q) > 0.32 for q in placed):
                placed.append(p)
        for p in placed:
            c.circle(p, 0.09, fill="#4B5563", width=0.4)
        c.text((x + long / 2, 0.45), words, pos="center", gap=0, size="footnotesize")
    c.text((0.35, 1.28), "lead", pos="right", gap=0, size="footnotesize")


@figure("i1-08-problem-buckyball-count", size=(0.7 * FULL, 2.7), kind="molecule-3d",
        alt="The front half of the cage of sixty carbon atoms. One ring of five in the middle is filled with a dark tint, and the five rings of six around it "
            "with a pale one.")
def half_cage(c):
    page(c, 0.7 * FULL, 2.7)
    atoms, fives = cage()
    points = np.array(atoms)
    n = points[fives[0]].mean(axis=0)
    n = n / np.linalg.norm(n)
    side = np.cross(n, (0.31, 0.9, 0.2))
    side /= np.linalg.norm(side)
    up = np.cross(n, side)
    q = points @ np.array([side, up, n]).T                       # the ring of five looks at the reader
    bonds = near(points, 160)
    assert len(bonds) == 90
    at, k = np.array((0.35 * FULL * 2.54, 3.43)), 0.0092
    five_ring = set(fives[0])
    other = {i: j for a, b in bonds for i, j in ((a, b), (b, a)) if not any(a in r and b in r for r in fives)}
    # a ring of six next to the five: two atoms of the five, their outer partners, and the two that close the ring
    mates = {i: {b if a == i else a for a, b in bonds if i in (a, b)} for i in range(60)}
    sixes = []
    for a, b in bonds:
        if a in five_ring and b in five_ring:
            p, r = other[a], other[b]
            for s in mates[p] - {a}:
                for t in mates[r] - {b}:
                    if t in mates[s]:
                        sixes.append([a, p, s, t, r, b])
    assert len(sixes) == 5
    flat = lambda i: tuple(at + k * q[i][:2])   # noqa: E731
    for r in sixes:
        c.polygon([flat(i) for i in r], fill="#F3E3B3", color=None)
    middle = q[fives[0]].mean(axis=0)
    c.polygon([flat(i) for i in sorted(fives[0], key=lambda i: math.atan2(q[i][1] - middle[1], q[i][0] - middle[0]))], fill=tint(MARK, 0.35), color=None)
    for a, b in bonds:
        if q[a][2] > -30 and q[b][2] > -30:
            c.segment(flat(a), flat(b), color=STICK, width=1.8)
    for i in range(60):
        if q[i][2] > -30:
            c.circle(flat(i), 0.14, fill=DARK, width=0.5)


@figure("i1-08-problem-judge-graphite", size=(FULL, 2.4), kind="crystal",
        alt="Three drawings of four sheets of graphite from the side. 1: sticks stand between the atoms of neighbouring sheets. 2: the sheets lie as close to "
            "each other as the atoms in one sheet. 3: the sheets are far apart, and single round atoms lie between them.")
def judge(c):
    page(c, FULL, 2.4)
    w = 4.3
    a = 0.52                                              # the distance of two atoms in a sheet, in cm
    for n in range(3):
        x = 0.05 + n * (w + 0.23)
        box(c, x, 0.1, x + w, 6.0)
        c.label((x + 0.32, 5.65), rf"\mathbf{{{n + 1}}}", pos="center", gap=0)
        gap = a if n == 1 else a * 336 / 142
        low = 3.05 - 1.5 * gap
        rows = [[(x + 0.6 + a * i, low + gap * j) for i in range(7)] for j in range(4)]
        if n == 0:
            for lower, upper in zip(rows, rows[1:], strict=False):
                for i in range(0, 7, 2):
                    c.segment(lower[i], upper[i], color=STICK, width=1.6)
        for r in rows:
            c.segment(r[0], r[-1], color=STICK, width=1.6)
            for p in r:
                c.circle(p, 0.13, fill=DARK, width=0.5)
        if n == 2:
            for j in range(3):
                for i, shift in enumerate((0.25, 1.4, 2.6)):
                    c.circle((x + 0.6 + shift + 0.18 * ((i + j) % 2), low + gap * (j + 0.5)), 0.2, fill=tint(DARK, 0.45), width=0.6)


# --------------------------------------------------------------------------------------------------------- the summary
@figure("i1-08-summary-group-14", size=(FULL, 3.5), kind="drawing",
        alt="A page with five rows, from carbon to lead. The bond to an atom of its own kind falls from 331 to 199, 162 and 152 kJ/mol; lead is a metal. The "
            "oxide of carbon is a gas of small molecules, that of silicon a frame, and germanium, tin and lead have solid oxides. Carbon and silicon like the "
            "oxidation number +4, germanium and tin +4 more than +2, and lead +2.")
def group(c):
    page(c, FULL, 3.5)
    heads = ((2.9, "its own kind"), (7.55, "its oxide"), (11.75, "oxidation number"))
    for x, words in heads:
        c.text((x, 8.55), words, pos="center", gap=0, size="footnotesize", color=MARK)
    rows = (("C", 331, "a gas", (1.0, 0.0)), ("Si", 199, "a frame", (1.0, 0.0)), ("Ge", 162, "a frame", (1.0, 0.35)),
            ("Sn", None, "a solid", (1.0, 0.6)), ("Pb", None, "a solid", (0.35, 1.0)))
    for i, (s, own, words, (four, two)) in enumerate(rows):
        y = 7.45 - 1.6 * i
        c.segment((0.1, y + 0.8), (FULL * 2.54 - 0.1, y + 0.8), color="light", width=0.8)
        el.atom(c, (0.6, y), s, r=0.42)
        if s == "Sn":
            own = 152
            say(NUMBER["Sn-Sn in gray tin"], own, 0, 0.6)
        elif own:
            say(NUMBER[f"{s}-{s}"], own, 0, 0.6)
        if own:
            c.segment((1.5, y), (1.5 + own * 0.0085, y), color=MARK, width=6)
            c.label((1.5 + own * 0.0085, y), str(own), pos="right", gap=5, size="footnotesize")
        else:
            c.text((1.5, y), "a metal", pos="right", gap=0, size="footnotesize")
        x = 6.55
        if s == "C":
            triatomic(c, x, y, "C", turn=12, r=0.14, arm=0.4, show="none")
        elif s == "Sn":                                     # rutile seen along its short edge: two O for each Sn
            for i2, j2 in ((i2, j2) for j2 in range(3) for i2 in range(4) if (i2 + j2) % 2 == 0):
                px, py, side = x - 0.6 + 0.4 * i2, y - 0.4 + 0.4 * j2, 1 if j2 % 2 == 0 else -1
                for d in (-1, 1):
                    el.atom(c, (px + 0.245 * d, py + 0.245 * d * side), "O", r=0.09, show="none")
                el.atom(c, (px, py), "Sn", r=0.13, show="none")
        elif s == "Pb":                                     # one O for each Pb
            for i2, j2 in ((i2, j2) for j2 in range(3) for i2 in range(4)):
                atom, r = ("Pb", 0.16) if (i2 + j2) % 2 == 0 else ("O", 0.1)
                el.atom(c, (x - 0.5 + 0.34 * i2, y - 0.34 + 0.34 * j2), atom, r=r, show="none")
        else:
            net(c, x - 0.42, y - 0.2, 3, 2, 0.42, middle=s, r=0.1, shake=0.0, seed=2)
        c.label((7.75, y + 0.2), ce({"Pb": "PbO"}.get(s, s + "O2")), pos="right", gap=0, size="footnotesize")
        c.text((7.75, y - 0.25), words, pos="right", gap=0, size="footnotesize")
        for x, v, n in ((10.9, four, "+4"), (12.6, two, "+2")):
            if v:
                c.circle((x, y), 0.55 * math.sqrt(v), fill=tint(DOWN, 0.75 if v < 1 else 0.35), width=0.7)
                c.label((x, y), n, pos="center", gap=0, size="footnotesize")


@figure("i1-08-periodic-carbon-to-lead", size=(0.9 * FULL, 3.2), kind="periodic-table",
        alt="The table of the elements with group 14 in colour: carbon dark, a solid without shine or clear like glass; silicon and germanium in "
            "yellow, half conductors; tin and lead in blue, metals.")
def periodic(c):
    kinds = {"C": "#43474D", "Si": "#F0CF7A", "Ge": "#F0CF7A", "Sn": "#8FB6D6", "Pb": "#8FB6D6"}
    ptable.ptable(c, colours=kinds)
    for x, colour, words in ((3.4, "#43474D", "many faces"), (6.9, "#F0CF7A", "semiconductor"), (11.0, "#8FB6D6", "metal")):
        ptable.square(c, x - 0.5, -1.0, colour, 0.3)
        c.text((x - 0.05, -1.0), words, pos="right", gap=0, size="footnotesize")


