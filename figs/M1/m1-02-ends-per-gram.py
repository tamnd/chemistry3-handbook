"""M1, Chapter 2, fig:gnt-ends-per-gram. The amount of countable ends in one gram against the molar mass."""

from _m1_02 import CHAIN, FULL, GREY, SHORT, Graph, bold, dot, figure, page, say, says

assert round(1000 / SHORT[0][0], 3) == 0.175 and round(1000 / 225_000, 4) == 0.0044


@figure("m1-02-ends-per-gram", size=(FULL, 2.65), aspect="auto", kind="graph",
        alt="A graph of the ends in one gram, in millimoles, against the molar mass from 0 to 240,000 grams per mole. The curve falls steeply: 0.175 at 5700, five points above 0.06 on the left, and 0.0044 at 225,000, close to zero.")
def ends(c):
    page(c, FULL, 2.65)
    g = Graph(c, (1.3, 1.05, 13.1, 5.9), (0, 240), (0, 0.2))
    g.frame([(v / 100, f"{v / 100:.2f}" if v else "0") for v in (0, 5, 10, 15, 20)], [(v, f"{v},000" if v else "0") for v in range(0, 201, 50)])
    g.names("molar mass in g/mol", "ends in 1 g, in mmol")
    g.line([(m, 1 / m) for m in [5 + 0.25 * k for k in range(100)] + list(range(30, 241, 2))], CHAIN, 1.8)
    for m, _, _ in SHORT:
        dot(c, g.x(m / 1000), g.y(1000 / m), 0.1)
    x, y = g.x(225), g.y(1 / 225)
    dot(c, x, y, 0.1)
    say(c, g.x(5.7) + 0.35, g.y(0.175), bold("5700 g/mol: 0.175 mmol"), pos="right", color=CHAIN)
    c.segment((x, y + 0.18), (x, y + 0.75), color=GREY, width=0.8)
    say(c, x + 0.4, y + 1.0, bold("225,000 g/mol: 0.0044 mmol"), pos="left", color=CHAIN)
    says(c, 13.1, 6.35, "computed")
