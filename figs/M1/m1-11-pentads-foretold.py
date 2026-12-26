"""M1, Chapter 11, fig:tac-pentads. The share of mmmm of nine samples as the law of the site foretells it from mm alone, against the measured share. On the grey line both are equal."""

from _m1_11 import GREY, ONE, THREE, TRIADS, graph, lines, mark, page, pentad, sigma, words
from chb.figlib import FULL, figure


@figure("m1-11-pentads-foretold", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="A square graph with the measured share to the right and the foretold share upwards, both from 76 to 92 percent. The nine points lie on the diagonal or a little above it.")
def pentads_foretold(c):
    page(c, FULL, 3.1)
    f = graph(c, (76, 92), (76, 92), (1.6, 1.6, 7.3, 7.0), [76, 80, 84, 88, 92], [76, 80, 84, 88, 92], "measured $mmmm$ (percent)", "foretold $mmmm$ (percent)")
    c.segment(f(76, 76), f(92, 92), color=GREY, width=1.1, dash="dashed")
    for r in TRIADS:
        mark(c, f(r["mmmm"], 100 * pentad(sigma(r["mm"] / 100))), "circle" if r["family"] == "L" else "square", ONE if r["family"] == "L" else THREE)
    for y, kind, colour, name in ((6.3, "circle", ONE, "five samples of catalyst L"), (5.6, "square", THREE, "four samples of catalyst H")):
        mark(c, (8.2, y), kind, colour)
        words(c, 8.55, y, name, pos="right")
    lines(c, 8.05, 4.3, ("from one number, $mm$, the law", "foretells another one"), pos="right", colour=GREY)
    lines(c, 8.05, 2.6, ("largest gap: 1.8 percentage", "points"), pos="right", colour=GREY)
