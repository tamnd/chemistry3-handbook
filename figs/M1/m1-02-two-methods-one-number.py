"""M1, Chapter 2, fig:gnt-two-methods. Table 5 of the lecture: the molar mass from the pressure against that from the ends."""

from _m1_02 import CHAIN, FULL, GREY, SHORT, SMALL, Graph, bold, dot, figure, page, say, says

assert [round(a / b, 2) for a, b, _ in SHORT] == [0.97, 1.0, 0.91, 1.06, 1.05]


@figure("m1-02-two-methods-one-number", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="A graph of the molar mass from the osmotic pressure against the molar mass from the ends, both up to 18,000 grams per mole. Five points lie on or beside the line of equal values: 5700, 7900, 8200, 11,700 and 15,800 on the upright axis. "
            "A dashed line for pairs is twice as steep, and no point is near it.")
def two(c):
    page(c, FULL, 3.0)
    g = Graph(c, (1.7, 1.05, 9.3, 6.6), (0, 18), (0, 18))
    ticks = [(v, {0: "0", 5: "5000"}.get(v, f"{v},000")) for v in (0, 5, 10, 15)]
    g.frame(ticks, ticks)
    g.names("from the ends, in g/mol", "from the pressure, in g/mol")
    g.line([(0, 0), (18, 18)], CHAIN, 1.6)
    g.line([(0, 0), (9, 18)], SMALL, 1.4, "dashed")
    for a, b, _ in SHORT:
        dot(c, g.x(b / 1000), g.y(a / 1000), 0.12, "ink")
    say(c, 9.5, 6.35, [bold("equal numbers:"), "each particle is", "one molecule"], pos="right", color=CHAIN)
    say(c, 9.5, 4.5, [bold("dashed line:"), "each particle is", "a pair"], pos="right", color=SMALL)
    say(c, 9.5, 2.6, ["five samples of", "cellulose acetate"], pos="right", color=GREY)
    says(c, 13.3, 1.4, "measured")
