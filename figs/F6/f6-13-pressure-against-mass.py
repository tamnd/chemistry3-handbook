"""F6, Chapter 13, fig:nmt-pressure-mass. The osmotic pressure of one gram in a litre at 25 degrees against the molar mass, both in steps of ten."""

from _f6_13 import FULL, GREY, INK, Graph, box, dot, figure, math, page, push, say

MASSES = (68.1, 1000, 10_000, 100_000, 1_000_000)


@figure("f6-13-pressure-against-mass", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="A graph with steps of ten on both axes. The molar mass runs from 10 to one million grams for each mole, the pressure from 1 to 100,000 pascals. Five black points lie on a falling straight line: 36,400 pascals at 68.1, "
            "about 2480 at 1000, 248 at 10,000, 25 at 100,000 and 2.5 at one million.")
def pressure(c):
    page(c, FULL, 3.0)
    g = Graph(c, (1.7, 1.25, 13.1, 7.0), (1, 6.25), (0, 5))
    names = ("1", "10", "100", "1000", "10,000", "100,000", "1,000,000")
    g.frame([(k, names[k]) for k in range(6)], [(k, names[k]) for k in range(1, 7)])
    at = lambda m: (g.x(math.log10(m)), g.y(math.log10(push(m))))
    c.segment(at(30), at(1_700_000), color=INK, width=1.0)
    for m in MASSES:
        dot(c, *at(m), "computed", 0.1)
    for m, words, dx, dy in ((68.1, ["one piece of rubber: 36,400 Pa", "water would stand 3.7 m high"], 0.95, 0.42), (100_000, ["a chain of 100,000 g/mol: 25 Pa", "water would stand 2.5 mm high"], -5.6, -0.35)):
        u, v = at(m)
        box(c, u + dx, v + dy - 0.68, u + dx + 5.0, v + dy + 0.3, GREY, "white", 0.7)
        say(c, u + dx + 0.12, v + dy, words, pos="right")
    say(c, 0.05, 7.35, "osmotic pressure in Pa", pos="right", color=GREY)
    say(c, 13.2, 0.35, "molar mass in g/mol", pos="left", color=GREY)
