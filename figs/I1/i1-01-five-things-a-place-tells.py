"""I1, Chapter 1, Section 1: what one square tells, sizes, prices, and four pairs for the check."""

import math

from chb.figlib import FULL, figure
from chb.figlib import elements as el

from _i1_01 import MARK, PRICE, RADIUS, ROWS, SERIES, Graph, Map, box, cross, page, say, words

COLOURS = "real"   # the element colours of the discs stay the same in the dark mode


@figure("i1-01-five-things-from-a-place", size=(FULL, 2.55), kind="periodic-table",
        alt="The square of sulfur, number 16, between its neighbours P, Cl, O and Se. Beside it five lines with marks for how sure they are. Outer electrons: 6, three "
            "marks. Oxidation numbers: +6, +4, -2, two marks. Size and price: larger than chlorine and smaller than selenium, one mark. Kind of element: "
            "non-metal, two marks. Kind of oxide: an acid, two marks.")
def five_things(c):
    page(c, FULL, 2.55)
    x, y, a = 2.15, 3.2, 1.3
    for s, dx, dy in (("P", -1, 0), ("Cl", 1, 0), ("O", 0, 1), ("Se", 0, -1)):
        u, v = x + dx * a, y + dy * a
        c.polygon([(u - a / 2, v - a / 2), (u + a / 2, v - a / 2), (u + a / 2, v + a / 2), (u - a / 2, v + a / 2)], fill="#F4F6F8", color="muted", width=0.6)
        c.label((u, v), rf"\mathrm{{{s}}}", pos="center", gap=0, color="mutedtext")
    b = 0.78
    c.polygon([(x - b, y - b), (x + b, y - b), (x + b, y + b), (x - b, y + b)], fill=el.colour("S"), width=1.4)
    c.label((x, y - 0.08), r"\mathrm{S}", pos="center", gap=0, size="LARGE")
    c.label((x - b, y + b), "16", pos="below right", gap=3)
    assert RADIUS["Cl"] < RADIUS["S"] < RADIUS["Se"] and PRICE["Se"][0] < PRICE["S"][0] < PRICE["Cl"][0]
    lines = (("outer electrons", "6", 3), ("oxidation numbers", "+6, +4, \u22122", 2), ("size and price", "atom larger than Cl, smaller than Se", 1),
             ("kind of element", "non-metal", 2), ("kind of oxide", "gives an acid", 2))
    for i, (what, says, sure) in enumerate(lines):
        v = 5.75 - 1.24 * i
        box(c, 4.75, v - 0.52, 13.4, v + 0.52)
        words(c, 5.0, v + 0.22, what, pos="right", color="mutedtext")
        words(c, 5.0, v - 0.22, says, pos="right")
        for k in range(3):
            c.circle((12.2 + 0.42 * k, v), 0.13, fill=MARK if k < sure else "white", color=MARK, width=1.0)


@figure("i1-01-size-over-the-map", size=(FULL, 2.95), kind="periodic-table",
        alt="Discs for the atoms of the main groups at one scale, in rows and columns as on the table. Down each column the discs grow, and along each "
            "row they shrink. The largest is caesium at the lower left, the smallest helium at the upper right.")
def sizes(c):
    page(c, FULL, 2.95)
    k, y = 0.0029, 6.95
    xs = [1.5 + 1.52 * i + (0.35 if i > 1 else 0) for i in range(8)]
    for x, g in zip(xs, (1, 2, 13, 14, 15, 16, 17, 18), strict=True):
        words(c, x, 7.25, str(g), color="mutedtext")
    for row in range(1, 7):
        line = ROWS[row].split()
        big = k * max(RADIUS[s] for s in line if s != ".")
        y -= big + 0.04
        words(c, 0.45, y, str(row), color="mutedtext")
        for x, s in zip(xs, line, strict=True):
            if s == ".":
                continue
            r = k * RADIUS[s]
            c.circle((x, y), r, fill="#CFE3E3", color=MARK, width=0.9)
            if r > 0.27:
                c.label((x, y), rf"\mathrm{{{s}}}", pos="center", gap=0)
            else:
                c.label((x + r, y), rf"\mathrm{{{s}}}", pos="right", gap=2)
        y -= big + 0.04


def shells(c, x, y, r, counts, charge, dots=0.06, turn=90.0):
    """An atom with its shells of electrons, the outer one at the radius r."""
    n = len(counts)
    c.circle((x, y), r, fill="#F4F6F8", color="ink", width=1.0)
    for i, m in enumerate(counts):
        q = r * (0.42 + 0.58 * i / (n - 1))
        if i < n - 1:
            c.circle((x, y), q, color="muted", width=0.6)
        for j in range(m):
            t = math.radians(turn + 360 * j / m)
            c.circle((x + q * math.cos(t), y + q * math.sin(t)), dots, fill="#1D4ED8", color="ink", width=0.3)
    c.circle((x, y), 0.29, fill="#F2B8A2", color="ink", width=0.6)
    c.label((x, y), f"+{charge}", pos="center", gap=0, size="footnotesize")


@figure("i1-01-misconception-more-electrons", size=(0.9 * FULL, 2.2), kind="structure",
        alt="Left, crossed out: a small circle with 11 dots for sodium and a larger one with 17 dots for chlorine. Right, both atoms at one scale with "
            "three shells. Sodium has a nucleus with +11, one outer electron and a radius of 166 pm; chlorine has +17, seven outer electrons and only 102 pm.")
def more_electrons(c):
    page(c, 0.9 * FULL, 2.2)
    box(c, 0.1, 0.1, 5.2, 5.45)
    for x, r, n, s in ((1.35, 0.8, 11, "Na"), (3.6, 1.12, 17, "Cl")):
        c.circle((x, 3.2), r, fill="white", width=1.0)
        for i in range(n):
            q, t = r * 0.86 * math.sqrt((i + 0.5) / n), 2.39996 * i
            c.circle((x + q * math.cos(t), 3.2 + q * math.sin(t)), 0.085, fill="#1D4ED8", color="ink", width=0.3)
        c.label((x, 1.6), rf"\mathrm{{{s}}}", pos="center", gap=0)
        words(c, x, 0.95, f"{n} electrons")
    cross(c, 0.5, 1.9, 4.8, 4.7)
    k = 0.0107
    for x, s, counts, z, printed in ((7.6, "Na", (2, 8, 1), 11, 166), (10.7, "Cl", (2, 8, 7), 17, 102)):
        r = k * RADIUS[s]
        shells(c, x, 3.2, r, counts, z)
        words(c, x, 0.95, say(RADIUS[s], printed) + " pm")
        c.label((x, 0.45), rf"\mathrm{{{s}}}", pos="center", gap=0)


@figure("i1-01-price-wall-chart", size=(FULL, 3.4), kind="graph",
        alt="The first ionization energy in kJ/mol against the group, one line for each row from 2 to 6. Every line climbs from left to right, and lower rows lie "
            "lower. Rings mark the steps down: at groups 13 and 16 in the rows 2, 3 and 4, none in row 5, and at bismuth in row 6.")
def price_chart(c):
    page(c, FULL, 3.4)
    g = Graph(c, 1.3, 1.05, 11.9, 8.0, (-0.35, 7.45), (200, 2400))
    g.frame(xs=range(8), xlabels=["1", "2", "13", "14", "15", "16", "17", "18"], ys=range(400, 2401, 400), xname="group", yname="kJ/mol")
    shapes = ("disc", "square", "triangle", "diamond", "disc")
    rings = []
    for n, row in enumerate(range(2, 7)):
        line = ROWS[row].split()
        pts = [(i, PRICE[s][0]) for i, s in enumerate(line)]
        g.line(pts[:2], color=SERIES[n], width=1.7)
        g.line(pts[1:3], color=SERIES[n], width=1.1, dash="dashed")
        g.line(pts[2:], color=SERIES[n], width=1.7)
        for i, (u, v) in enumerate(pts):
            g.dot(u, v, SERIES[n], r=0.08, shape=shapes[n], hollow=n == 4)
            if i and v < pts[i - 1][1]:
                rings.append(line[i])
                g.ring(u, v, r=0.2)
        x, y = g.p(*pts[-1])
        words(c, x + 0.2, y, f"row {row}", pos="right", color=SERIES[n])
    assert set(rings) == set("B O Al S Ga Se Bi".split()), rings


@figure("i1-01-check-which-of-two", size=(0.9 * FULL, 2.4), kind="periodic-table",
        alt="An empty map of the main groups. Two squares have the letter A: group 2 row 3 and group 17 row 3. B: group 15 row 3 and group 2 row 6. "
            "C: group 15 row 2 and group 16 row 3. D: group 13 rows 3 and 4.")
def which_of_two(c):
    page(c, 0.9 * FULL, 2.4)
    m = Map(c, 0.9, 5.45, 1.3, 0.85)
    m.all(words=False)
    m.heads()
    for (letter, pair), fill in zip((("A", "Mg Cl"), ("B", "P Ba"), ("C", "N S"), ("D", "Al Ga")), ("#CFE0F5", "#F9E3C2", "#CDE9E4", "#EBD3EE"), strict=True):
        for s in pair.split():
            m.square(s, fill, width=1.2, color="ink", word=letter)
