"""P6, Chapter 11, fig:rdf-problem-trays. Three pieces of trays and three curves out of order (simulated)."""

from _p6_11 import BEADS, FACTOR, FULL, GREY, TRAYS, graph, page, through, top, tray, words

from chb.figlib import figure


@figure("p6-11-problem-three-trays", size=(FULL, 3.3), kind="drawing",
        alt="Top row: three square pieces of trays, numbered 1 to 3, with few beads, more beads and beads that nearly fill "
            "it. Bottom row: three curves, A, B and C. A has a high first peak and three hills. B has one low peak. C has a "
            "middle peak and one weak hill after it.")
def fig(c):
    page(c, FULL, 3.3)
    order = ("beads-66", "beads-12", "beads-39")
    for i, name in enumerate(("beads-12", "beads-39", "beads-66")):
        x0 = 0.95 + 4.4 * i
        tray(c, x0, 4.55, 3.3 / 60, TRAYS[name], (20, 20, 80, 80), light=0.6)
        words(c, x0 - 0.3, 7.6, str(i + 1), size="large")
        f = graph(c, (x0, 1.35, x0 + 3.3, 3.7), (0, 24), (0, 6), (0, 6, 12, 18, 24), (0, 1, 2, 4, 6), "distance / mm", "$g$" if i == 0 else "")
        c.segment(f(0, 1), f(24, 1), color=GREY, width=0.9, dash="dashed")
        through(c, f, BEADS[order[i]], color=FACTOR, width=1.5)
        words(c, x0 + 2.9, 3.4, "ABC"[i], size="large")
        g = BEADS[name]
        print(name, "first", top(g, 5, 9), "valley", top(g, 7, 12, True), "second", top(g, 10, 15), "third", top(g, 15.5, 20), "at 18", [v for x, v in g if abs(x - 18) < 0.3])
