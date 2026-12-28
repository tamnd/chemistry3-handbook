"""M1, Chapter 14: the measured number average after each round against the wish that it stays."""

from _m1_14 import ONE, WRONG, cross, dot, graph, page, rounds, says, words

from chb.figlib import FULL, figure

H = 2.4


@figure("m1-14-error-recycled-is-new", size=(FULL, H), aspect="auto", kind="graph",
        alt="Number average against the rounds in the extruder. A dashed level line at 28,200 grams per mole is struck out. The measured "
             "points fall from 28,200 to 14,900.")
def not_new(c):
    page(c, FULL, H)
    f = graph(c, (-0.2, 4.3), (0, 34), (1.3, 1.25, 10.4, 4.95), (0, 1, 2, 3, 4), (0, 10, 20, 30), "rounds in the extruder", "$M_\\mathrm{n}$ in 1000 g/mol")
    pts = [(r[0], r[1] / 1000) for r in rounds()]
    top = pts[0][1]
    c.path([f(0, top), f(4.2, top)], color=WRONG, width=1.3, dash="dashed")
    cross(c, *f(2.5, top), 0.22)
    c.path([f(*p) for p in pts], color=ONE, width=0.9)
    for p in pts:
        dot(c, f(*p))
    words(c, 10.6, f(0, top)[1], "as good as new", WRONG, "right")
    words(c, 10.6, f(0, pts[-1][1])[1], "what was found", ONE, "right")
    says(c, 13.2, 0.3, "measured")
