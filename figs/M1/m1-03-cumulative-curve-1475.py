"""M1, Chapter 3, fig:avg-cumulative. The 57 lines of the certificate of SRM 1475 as points."""

from _m1_03 import FULL, GREY, MASS, ROWS, Graph, below, figure, log_axis, page, say, says

assert abs(below(4.47) - 50) < 0.1 and abs(100 - below(5.161) - 6.3) < 1e-9


@figure("m1-03-cumulative-curve-1475", size=(FULL, 3.05), aspect="auto", kind="graph",
        alt="A graph of the percentage of the mass below a molar mass, against the molar mass on a logarithmic axis. Fifty-seven points rise from 0 at 630 grams per mole in the form of a long S to 100 at 740,000. A dashed line marks 50 percent at 29,500 grams per "
            "mole.")
def climb(c):
    page(c, FULL, 3.05)
    g = Graph(c, (1.35, 1.1, 13.1, 6.8), (2.7, 6.0), (0, 104))
    log_axis(g, [0, 20, 40, 60, 80, 100])
    g.names(y="percent of the mass in shorter chains")
    c.path([(g.r[0], g.y(50)), (g.x(4.47), g.y(50)), (g.x(4.47), g.r[1])], color=GREY, width=1.1, dash="dashed")
    c.path([(g.x(5.161), g.r[3]), (g.x(5.161), g.r[1])], color=GREY, width=1.1, dash="dashed")
    for a, b in ROWS:
        c.circle((g.x(a), g.y(b)), 0.075, n=16, color=MASS, fill=MASS, width=0.4)
    say(c, g.x(4.47) + 0.12, g.y(7), "29,500", pos="right", color=GREY)
    say(c, g.x(5.161) + 0.12, g.y(60), ["above this line", "are 6.3 percent"], pos="right", color=GREY)
    says(c, 13.1, 7.1, "measured")
