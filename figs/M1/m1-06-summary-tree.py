"""M1, Chapter 6, fig:gel-summary-tree. The chapter in one picture."""

from _m1_06 import ONE, THREE, TWO, WRONG, arm, graph, loose, mass_mean, net, number_mean, page, unit, words

from chb.figlib import FULL, figure


@figure("m1-06-summary-tree", size=(FULL, 2.9), kind="graph",
        alt="Left: a dot with an arrow that comes in and two arms that lead out, with the rule for the gel point under it. Right: the mass average climbs without a top at p = 0.5, the number average stays small, and the share of the net begins at the same place and climbs to 1.")
def summary_tree(c):
    page(c, FULL, 2.9)
    m = (2.0, 4.9)
    c.arrow((0.3, 4.9), (1.75, 4.9), color=TWO, width=2.2)
    for a in (35, -35):
        arm(c, m, a, 1.4, width=1.5, r=0.09)
    unit(c, m, 0.22)
    c.label((2.15, 3.2), r"(f-1)\,p > 1", pos="center")
    words(c, 2.15, 2.75, "some walks never end")
    c.label((2.15, 1.75), r"p_\mathrm{c} = \frac{1}{f-1}", pos="center", color=WRONG)
    f = graph(c, (0, 1), (0, 20), (5.4, 1.25, 11.8, 6.4), [0, 0.25, 0.5, 0.75, 1], [0, 5, 10, 15, 20], "conversion of the arms", "units, as a mean")
    c.path([f(k / 500, mass_mean(k / 500)) for k in range(232)], color=TWO, width=2.2)
    c.path([f(k / 500, number_mean(k / 500)) for k in range(251)], color=ONE, width=2.0, dash="dashed")
    c.path([f(0.5, 0)] + [f(0.5 + k / 200, 20 * (1 - loose(0.5 + k / 200))) for k in range(1, 101)], color=THREE, width=2.2)
    c.segment(f(0.5, 0), f(0.5, 20), color=WRONG, width=1.3, dash="dotted")
    assert mass_mean(231 / 500) < 20
    words(c, *f(0.4, 12), "mass average", TWO, "left")
    words(c, *f(0.57, 2.2), "number average", ONE, "right")
    words(c, *f(0.63, 7), "share of the net", THREE, "right")
    for t, v in (("0 \\%", 0), ("50 \\%", 10), ("100 \\%", 20)):
        words(c, 11.95, f(0, v)[1], t, THREE, "right")
