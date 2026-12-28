"""Q2, Chapter 9, fig:spr-check-step. Check question: three runs of the same box with three time steps."""

from _q2_09 import FULL, argon, graph, page, through, words

from chb.figlib import figure


@figure("q2-09-check-too-long-a-step", size=(FULL, 2.5), kind="graph",
        alt="Three small graphs A, B and C of the total energy against time, all with the same scale. A is a flat line. B jumps up and down over "
            "most of the height of the graph. C is flat with small ripples.")
def fig(c):
    page(c, FULL, 2.5)
    t = argon("traces")
    for i, (name, run) in enumerate((("A", 10), ("B", 60), ("C", 40))):
        x = 1.3 + 4.35 * i
        f = graph(c, (x, 1.4, x + 3.2, 5.0), (0, 10), (-0.02, 0.1), (0, 5, 10), (0, 0.05, 0.1) if not i else (), "time / ps", "total energy" if not i else "", xat=-0.02)
        through(c, f, [(r["time_ps"], r["total_minus_start_kJ_mol"]) for r in t if r["run"] == run], width=1.2)
        words(c, x + 2.9, 5.4, name, size="large")
