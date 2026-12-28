"""Q2, Chapter 10, fig:irn-carbon-shifts. Computed over measured shift for the thirteen carbon atoms."""

from _q2_10 import FULL, GREY, HYBRID, SMALL, computed, graph, page, thirteen, tms, words

from chb.figlib import figure


@figure("q2-10-carbon-shifts-computed", size=(FULL, 3.3), kind="graph",
        alt="A graph with the measured shift across and the computed shift upward, both from 0 to 220. Thirteen rings lie near the thin line of equal numbers: "
            "eight below 60, two of propene near 116 and 134, and the two of C=O near 176 and 207, which lie farthest from the line.")
def fig(c):
    page(c, FULL, 3.3)
    f = graph(c, (1.6, 1.35, 9.4, 7.4), (0, 220), (0, 220), (0, 50, 100, 150, 200), (0, 50, 100, 150, 200), "measured shift / ppm", "computed shift / ppm", low=0.85)
    c.segment(f(0, 0), f(220, 220), color=GREY, width=0.8, dash="dashed")
    ref = tms()
    for m, k, d, s in thirteen():
        computed(c, [f(d, ref - s)], color=HYBRID)
        if d > 45:
            name = {"CO": "C=O of", "CH": "CH of", "CH2": "CH$_2$ of", "CH3": "CH$_3$ of"}[k] + " " + m.replace("-", " ")
            words(c, f(d, 0)[0] + 0.2, f(0, ref - s)[1] - (0.62 if m == "methanol" else 0.22), name, pos="right", size=SMALL)
