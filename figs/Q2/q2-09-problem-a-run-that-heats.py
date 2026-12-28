"""Q2, Chapter 9, fig:spr-heats. Problem: a total energy that climbs all the time."""

from _q2_09 import FULL, argon, graph, page, through

from chb.figlib import figure


@figure("q2-09-problem-a-run-that-heats", size=(FULL, 2.4), kind="graph",
        alt="The total energy of the box, for each ball, minus that of the start, over one picosecond. It climbs all the time, to 0.47 kilojoule per mole.")
def fig(c):
    page(c, FULL, 2.4)
    q = [(r["time_ps"], r["total_minus_start_kJ_mol"]) for r in argon("traces") if r["run"] == "simple-2.5"]
    assert round(q[-1][1], 2) == 0.47 and all(b[1] >= a[1] - 0.002 for a, b in zip(q, q[1:]))
    f = graph(c, (2.4, 1.4, 11.4, 5.1), (0, 1), (0, 0.5), (0, 0.2, 0.4, 0.6, 0.8, 1), (0, 0.1, 0.2, 0.3, 0.4, 0.5), "time / ps", "total energy minus start / (kJ/mol for each ball)")
    through(c, f, q, width=1.8)
