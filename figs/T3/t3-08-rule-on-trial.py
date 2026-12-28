"""T3, Chapter 8, fig:dgr-rule-on-trial. The 1055 substances as dots in four fields: what the rule says and what the test found."""

from _t3 import RIGHT, WRONG, page, says, wall, words
from _t3_08 import COUNTS, four_counts, rule, table

from chb.figlib import FULL, figure


@figure("t3-08-rule-on-trial", size=(FULL, 3.6), kind="graph",
        alt="Four fields of dots. The rule says yes and the substance was ready: 263. Yes but not ready: 124. No but ready: 93. No "
            "and not ready: 575. The fields top left and bottom right are the right answers.")
def views(c):
    page(c, FULL, 3.6)
    assert COUNTS == four_counts(table(), rule)
    X, Y = (3.3, 8.2), (7.45, 3.75)
    words(c, X[0] + 2.15, 8.55, "was ready")
    words(c, X[1] + 2.15, 8.55, "was not ready")
    words(c, 1.6, 6.3, ["the rule", "says yes"])
    words(c, 1.6, 2.4, ["the rule", "says no"])
    for n, i, j, ink, t in ((COUNTS[0], 0, 0, RIGHT, "right yes"), (COUNTS[1], 1, 0, WRONG, "wrong yes"), (COUNTS[2], 0, 1, WRONG, "wrong no"), (COUNTS[3], 1, 1, RIGHT, "right no")):
        wall(c, X[i], Y[j], [(n, "dot" if ink == RIGHT else "ring", ink)], cols=30, step=0.155, r=0.05)
        words(c, X[i], Y[j] + 0.42, f"{n}  {t}", pos="right", colour=ink)
    c.segment((X[1] - 0.2, 0.6), (X[1] - 0.2, 8.3), color="light", width=0.9)
    c.segment((0.5, 4.75), (13.0, 4.75), color="light", width=0.9)
    says(c, 13.1, 0.25, "counted with one dot for each substance")
