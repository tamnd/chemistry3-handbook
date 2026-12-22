"""P2, Chapter 12, fig:cor-faraday-runs. The Faraday constant from each of the 31 runs of Craig and co-authors, 1960."""

import csv

from _p2_12_push import F, M_AG

from chb.figlib import BACK, FULL, figure, tint
from chb.figlib import physics as ph

RUNS = "data/P2/craig-1960/extract/runs.csv"


@figure("p2-12-faraday-runs", size=(FULL, 3.0), kind="graph",
        alt="Thirty-one points, one for each run, with the Faraday constant between 96,480 and 96,493 coulombs per mole. "
            "Filled points are silver of the mint, runs 1 to 17, and open points are purified silver, runs 18 to 31. "
            "They scatter on both sides of the line of today's value, 96,485.33. A band shows the final value of the "
            "paper with its uncertainty, 96,485.6 plus or minus 1.6.")
def runs(c):
    with open(RUNS) as h:
        rows = [(int(r["run"]), r["silver"].startswith("mint"), 1000 * M_AG / float(r["equivalent_mg_per_C"])) for r in csv.DictReader(h)]
    assert len(rows) == 31 and round(sum(r[2] for r in rows) / 31, 1) == 96486.2
    value, unc = 1000 * M_AG / 1.117972, 1000 * M_AG / 1.117972 * 0.000019 / 1.117972
    assert round(value, 1) == 96485.6 and round(unc, 1) == 1.6
    f = ph.Frame(c, (0, 32), (96480, 96493), box=(0, 0, 11.6, 4.8))
    y0, y1 = f(0, value - unc)[1], f(0, value + unc)[1]
    c.path([(0, y0), (11.6, y0), (11.6, y1), (0, y1)], closed=True, color=None, fill=tint("accent", 0.82), layer=BACK)
    c.segment((0, f(0, F)[1]), (11.6, f(0, F)[1]), width=1.2)
    c.arrow((0, 0), (0, 5.2), width=0.9)
    c.arrow((0, 0), (12.0, 0), width=0.9)
    for v in range(96480, 96493, 2):
        y = f(0, v)[1]
        c.segment((-0.08, y), (0, y), width=0.8)
        c.text((-0.2, y), f"{v:,}", pos="left", gap=0, size="footnotesize")
    for n in (1, 5, 10, 15, 20, 25, 30):
        x = f(n, 96480)[0]
        c.segment((x, 0), (x, -0.08), width=0.8)
        c.text((x, -0.32), str(n), size="footnotesize")
    c.text((0, 5.5), "$F$ in C/mol", pos="right", gap=0)
    c.text((6.0, -0.85), "number of the run")
    for n, mint, v in rows:
        c.circle(tuple(f(n, v)), 0.1, n=24, width=1.0, color="accent", fill="accent" if mint else "white")
    c.text((11.8, f(0, F)[1] - 0.05), "today: 96,485.33", pos="right", gap=0)
    c.text((11.8, y1 + 0.12), "band: 1960", pos="right", gap=0, color="accent")
