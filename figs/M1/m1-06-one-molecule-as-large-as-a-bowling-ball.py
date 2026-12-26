"""M1, Chapter 6, fig:gel-one-molecule-as-large-as-a-bowling-ball. The mass of one molecule."""

import math

from _m1_06 import GREY, ONE, THREE, TWO, dot, lines, net, page, words

from chb.figlib import FULL, figure


@figure("m1-06-one-molecule-as-large-as-a-bowling-ball", size=(FULL, 2.1), kind="graph",
        alt="An axis for the molar mass in factors of a million, from 1 to ten to the thirtieth. Water stands at 18, a chain of a plastic bag at 100,000, a large molecule near the gel point between them and the ball, and the ball at three times ten to the twenty-seventh.")
def one_molecule_as_large_as_a_bowling_ball(c):
    page(c, FULL, 2.1)
    X = lambda e: 0.9 + e * 0.385
    c.arrow((0.7, 1.6), (12.9, 1.6), color="ink", width=1.1)
    for e in range(0, 31, 6):
        c.segment((X(e), 1.5), (X(e), 1.7), color="ink", width=1.0)
        c.label((X(e), 1.18), "1" if e == 0 else rf"10^{{{e}}}", pos="center")
    words(c, 6.7, 0.5, "mass of one mole of the molecule, g/mol")
    ball = math.log10(5000 * 6.022e23)
    assert abs(ball - 27.48) < 0.01
    for e, ink, rows in ((math.log10(18), ONE, ["water"]), (5, THREE, ["chain of a", "plastic bag"]), (10, GREY, ["near the", "gel point"]), (ball, TWO, ["bowling ball,", "one net"])):
        c.segment((X(e), 1.6), (X(e), 3.1), color=ink, width=1.1)
        dot(c, (X(e), 1.6), "circle", ink, 0.13)
        lines(c, X(e), 3.62, rows, ink)
