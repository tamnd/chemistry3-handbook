"""T4, Chapter 10, fig:ole-selectivity-and-carbon. Ethene and carbon dioxide for one tonne of ethylene oxide against the selectivity."""

from _t4_10 import ASH, FULL, GOOD, ash_per_tonne, dot, ethene_per_tonne, figure, graph, page, says, words

H = 3.3


@figure("t4-10-selectivity-and-carbon", size=(FULL, H), aspect="auto", kind="graph",
        alt="Two falling curves against the selectivity from 60 to 100 percent. Ethene falls from 1.06 to 0.64 tonnes, with 0.80 at 80 percent and 0.71 at 90. "
            "Carbon dioxide falls from 1.33 tonnes to zero, with 0.50 at 80 percent and 0.22 at 90.")
def views(c):
    page(c, FULL, H)
    g = graph(c, (1.3, 1.35, 11.2, 7.2), (60, 100), (0, 1.4), [60, 70, 80, 90, 100], [0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2, 1.4], r"selectivity in \%", "tonnes for one tonne of ethylene oxide")
    for f_, ink in ((ethene_per_tonne, GOOD), (ash_per_tonne, ASH)):
        c.path([g(60 + k / 2, f_((60 + k / 2) / 100)) for k in range(81)], color=ink, width=2.0)
        for s in (80, 90):
            dot(c, *g(s, f_(s / 100)), kind="invented", colour=ink)
    for s, a, b in ((80, 0.80, 0.50), (90, 0.71, 0.22)):
        words(c, g(s, a)[0] + 0.1, g(s, a)[1] + 0.35, f"{a:.2f}", colour=GOOD)
        words(c, g(s, b)[0] + 0.15, g(s, b)[1] + 0.35, f"{b:.2f}", colour=ASH)
    words(c, 11.4, g(100, 0.637)[1], "ethene", pos="right", colour=GOOD)
    words(c, 11.4, g(100, 0.12)[1], ["carbon", "dioxide"], pos="right", colour=ASH)
    says(c, 13.2, 0.3, "computed")
