"""T6, Chapter 12, Section 12.3, check. Four curves in a film."""

from _t6 import A, GREY, LINE, page, says, words
from _t6_12 import SKIN, film_curve, liquid

from chb.figlib import FULL, figure

H = 2.0


@figure("t6-12-check-read-ha", size=(FULL, H), kind="graph",
        alt="Four small graphs of a gas in a film, from the skin on the left to the bulk on the right. P falls steeply and is at zero after half of the film. Q is a straight line that ends at zero. R sags and ends at zero. S is a straight line that ends a little above half and goes on level.")
def way(c):
    page(c, FULL, H)
    curves = (("P", lambda u: film_curve(u, 6)), ("Q", lambda u: 1 - u), ("R", lambda u: film_curve(u, 2.2)), ("S", lambda u: 1 - 0.45 * u))
    for i, (name, f) in enumerate(curves):
        x0 = 0.45 + 3.3 * i
        x1, x2, y0, y1 = x0 + 2.0, x0 + 2.85, 1.0, 3.9
        words(c, (x0 + x2) / 2, 4.55, name)
        liquid(c, x1, y0, x2, y1)
        c.segment((x0, y0), (x2, y0), color=LINE, width=1.0)
        c.segment((x0, y0), (x0, y1), color=SKIN, width=2.2)
        c.segment((x1, y0), (x1, y1), color=GREY, width=1.0, dash="dashed")
        c.path([(x0 + 2.0 * j / 80, y0 + 2.6 * f(j / 80)) for j in range(81)] + [(x2, y0 + 2.6 * f(1))], color=A, width=2.2)
        words(c, (x0 + x1) / 2, 0.68, "film", colour="mutedtext")
        words(c, (x1 + x2) / 2, 0.68, "bulk", colour="mutedtext")
    says(c, 13.35, 0.2, "model")
