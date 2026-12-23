"""I1, Chapter 1: figures of the exercises."""

from chb.figlib import FULL, figure

from _i1_01 import PRICE, RADIUS, SERIES, Graph, box, ce, page, say, words

COLOURS = "real"   # the same two colours in every graph of the exercises


@figure("i1-01-problem-unknown-element", size=(0.85 * FULL, 2.0), kind="drawing",
        alt="A card with five lines about an element E. Highest oxide EO3. This oxide gives an acid with water. Compound with hydrogen H2E. Radius of the atom 120 pm. "
            "First ionization energy 941 kJ/mol.")
def unknown(c):
    page(c, 0.85 * FULL, 2.0)
    box(c, 0.1, 0.1, 11.3, 4.95)
    lines = (("highest oxide", ce("EO3")), ("this oxide with water", r"\text{an acid}"), ("compound with hydrogen", ce("H2E")),
             ("radius of the atom", say(RADIUS["Se"], 120) + r"\ \mathrm{pm}"), ("price of the first electron", say(PRICE["Se"][0], 941) + r"\ \mathrm{kJ/mol}"))
    for i, (what, says) in enumerate(lines):
        y = 4.4 - 0.94 * i
        if i:
            c.segment((0.4, y + 0.47), (11.0, y + 0.47), color="light", width=0.6)
        words(c, 0.5, y, what, pos="right", color="mutedtext")
        c.label((6.9, y), says, pos="right", gap=0)


@figure("i1-01-problem-two-views", size=(0.95 * FULL, 2.9), kind="graph",
        alt="Two lines over the eight main group elements of row 4, K to Kr. One falls steeply from K to Ga and then stays level. The other climbs, with a small step down at Ga and "
            "at Se. The left axis goes from 100 to 220, the right axis from 400 to 1400, both without a name.")
def two_views(c):
    page(c, 0.95 * FULL, 2.9)
    line = "K Ca Ga Ge As Se Br Kr".split()
    g = Graph(c, 1.1, 0.95, 11.5, 6.6, (-0.4, 7.4), (100, 220))
    h = Graph(c, 1.1, 0.95, 11.5, 6.6, (-0.4, 7.4), (300, 1500))
    g.frame(xs=range(8), xlabels=[rf"\mathrm{{{s}}}" for s in line], ys=range(100, 221, 20))
    c.segment((11.5, 0.95), (11.5, 6.6), width=0.7)
    for v in range(400, 1401, 200):
        _, y = h.p(0, v)
        c.segment((11.5, y), (11.6, y), width=0.7)
        c.label((11.6, y), str(v), pos="right", size="footnotesize", gap=2, tick=True)
    a, b = [(i, RADIUS[s]) for i, s in enumerate(line)], [(i, PRICE[s][0]) for i, s in enumerate(line)]
    g.line(a, color=SERIES[0], width=2.0)
    h.line(b, color=SERIES[1], width=2.0, dash="dashed")
    for q in a:
        g.dot(*q, SERIES[0], r=0.09)
    for q in b:
        h.dot(*q, SERIES[1], r=0.09, shape="square")


@figure("i1-01-problem-broken-trend", size=(0.95 * FULL, 2.7), kind="graph",
        alt="Radii in pm against the rows 2 to 6. Group 2: 96, 141, 176, 159, 215. Group 13: 84, 121, 122, 142, 145.")
def broken(c):
    page(c, 0.95 * FULL, 2.7)
    g = Graph(c, 1.2, 1.1, 11.0, 6.1, (1.7, 6.5), (60, 235))
    g.frame(xs=range(2, 7), ys=range(80, 221, 20), xname="row", yname="radius in pm")
    first = [(2 + i, RADIUS[s]) for i, s in enumerate(("Be", "Mg", "Ca", "Sr", "Ba"))]
    say(first[3][1], 195)
    first[3] = (5, 159)                       # the printing error of the exercise, on purpose
    second = [(2 + i, RADIUS[s]) for i, s in enumerate(("B", "Al", "Ga", "In", "Tl"))]
    for pts, colour, shape, name in ((first, SERIES[0], "disc", "group 2"), (second, SERIES[1], "square", "group 13")):
        g.line(pts, color=colour, width=1.8)
        for u, v in pts:
            x, y = g.dot(u, v, colour, shape=shape)
            up = colour == SERIES[0]
            c.label((x, y), f"{v:.0f}", pos="above" if up else "below", gap=6, size="footnotesize")
        x, y = g.p(*pts[-1])
        words(c, x + 0.25, y, name, pos="right", color=colour)
