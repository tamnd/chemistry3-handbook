"""P2, Chapter 3, fig:hea-rossini-runs. The 18 flames of Rossini (1931), with and without the correction that he withdrew."""

import csv
import os
import statistics as st

from _p2_03 import ROOT, SYSTEM

from chb.figlib import BACK, FULL, figure, tint
from chb.figlib import physics as pl

with open(os.path.join(ROOT, "data", "P2", "rossini-1931", "extract", "combustion.csv"), encoding="utf-8") as file:
    ROWS = list(csv.DictReader(file))
SETS = {s: [(int(r["Q"]) + int(r["to_25C"]), int(r["to_1atm"]), len(r["run"].replace("S-", "")) == 1) for r in ROWS
            if r["set"] == s] for s in "12"}
OLD = "#8A5A2B"                                        # the values with the correction that was withdrawn
MEAN = {s: st.mean(q for q, _, _ in rows) for s, rows in SETS.items()}
ERROR = {s: st.stdev([q for q, _, _ in rows]) / 3 for s, rows in SETS.items()}
assert (round(MEAN["1"]), round(MEAN["2"]), round(ERROR["1"]), round(ERROR["2"])) == (285756, 285788, 18, 10)
assert [round(st.stdev([q for q, _, _ in SETS[s]])) for s in "12"] == [55, 30]
assert [round(st.stdev([q + p for q, p, _ in SETS[s]])) for s in "12"] == [66, 37]
assert [round(st.mean([q + p for q, p, _ in SETS[s]])) for s in "12"] == [285749, 285781]


@figure("p2-03-rossini-runs", size=(FULL, 3.6), aspect="auto", kind="graph",
        alt="A dot plot of 18 heats between 285,640 and 285,860 joules for each mole. The nine runs of the first set "
            "spread from 285,652 to 285,812 around 285,756. The nine runs of the second set spread from 285,743 to "
            "285,827 around 285,788. A cross beside most of the dots shows the value with the pressure correction, and the crosses spread "
            "more than the dots.")
def rossini_runs(c):
    f = pl.Frame(c, (285640, 285860), (0, 21), box=(0, 0, 11.6, 9.4))
    f.axes(r"\mathrm{heat\ of\ 1\ mol}", "", "J", xticks=range(285640, 285861, 40),
           xticklabels=[rf"285{{,}}{x - 285000}" for x in range(285640, 285861, 40)], yticks=[], over=(0.4, 0.5))
    for s, top, words in (("1", 20.4, "Set I"), ("2", 9.6, "Set II")):
        m, e = MEAN[s], ERROR[s]
        c.path([f(m - e, top - 9.4), f(m + e, top - 9.4), f(m + e, top), f(m - e, top)], closed=True, color=None,
               fill=tint(SYSTEM, 0.75), layer=BACK)
        c.segment(f(m, top - 9.4), f(m, top), color=SYSTEM, width=1.0)
        c.text(f(285643, top - 0.7), words, pos="right", gap=0)
        for i, (q, p, inner) in enumerate(SETS[s]):
            y = top - 0.9 - i
            c.segment(f(q, y), f(q + p, y), color=OLD, width=0.6)
            x = f(q + p, y)
            for d in ((0.07, 0.07), (0.07, -0.07)):
                c.segment((x[0] - d[0], x[1] - d[1]), (x[0] + d[0], x[1] + d[1]), color=OLD, width=0.9)
            c.point(f(q, y), color=SYSTEM, r=2.3, hollow=not inner)
