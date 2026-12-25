"""P6, Chapter 11, fig:rdf-many-centres. The ratio around one bead, ten beads and 88 beads (simulated)."""

from _p6_11 import FULL, GREY, RED, TRAY, dist, graph, inner, page, ratios, steps, words

from chb.figlib import figure


@figure("p6-11-many-centres", size=(FULL, 2.6), kind="graph",
        alt="Three column graphs from 0 to 24 millimetres. Around one bead the columns jump between 0 and 2. For ten beads "
            "they jump less. For 88 beads they are zero up to 6 millimetres, then 1.5, 1.2, 0.75, and near one after that.")
def fig(c):
    page(c, FULL, 2.6)
    some = inner(TRAY)
    sets = ([RED], sorted(some, key=lambda i: dist(TRAY[i], TRAY[RED]))[:10], some)
    for x0, s, name in zip((0.95, 5.35, 9.75), sets, ("one bead", "ten beads", "88 beads")):
        v = ratios(TRAY, s, low=0, n=10)
        f = graph(c, (x0, 1.35, x0 + 3.3, 5.0), (0, 20), (0, 2.5), (0, 6, 12, 18), (0, 1, 2), "distance / mm", "ratio" if x0 < 1 else "")
        steps(c, f, v, 0, 2)
        c.segment(f(0, 1), f(20, 1), color=GREY, width=1.0, dash="dashed")
        words(c, x0 + 1.75, 5.35, name)
    assert [round(x, 1) for x in v[3:8]] == [1.5, 1.2, 0.7, 1.0, 1.1] or print(v)
