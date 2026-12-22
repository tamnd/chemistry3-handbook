"""P2, Chapter 12, fig:cor-data-five-kinds. The 31 runs of 1960, put into five rows by the kind of silver."""

import csv
import statistics as st

from _p2_12_push import F, M_AG

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

RUNS = "data/P2/craig-1960/extract/runs.csv"
KINDS = (("mint 1 hydrogen", "mint, lot 1, hydrogen"), ("mint 2 hydrogen", "mint, lot 2, hydrogen"),
         ("purified hydrogen", "purified, hydrogen"), ("mint 2 vacuum", "mint, lot 2, vacuum"),
         ("purified vacuum", "purified, vacuum"))
MEANS = {"mint 1 hydrogen": (6, 96486.9, 0.8), "mint 2 hydrogen": (4, 96487.7, 1.4), "purified hydrogen": (5, 96486.6, 0.4),
         "mint 2 vacuum": (7, 96485.4, 0.3), "purified vacuum": (9, 96485.6, 0.7)}


def _rows():
    with open(RUNS) as h:
        return [{"n": int(r["run"]), "kind": r["silver"], "q": float(r["charge_C"]), "m": float(r["silver_dissolved_g"]),
                 "sed": float(r["sediment_g"]), "it": float(r["time_s"]) * float(r["current_A"]),
                 "f": 1000 * M_AG / float(r["equivalent_mg_per_C"])} for r in csv.DictReader(h)]


def mean(v):
    return st.mean(v), st.stdev(v) / len(v) ** 0.5


ROWS = _rows()
GROUP = {k: [r["f"] for r in ROWS if r["kind"] == k] for k, _ in KINDS}


def _test():
    """The numbers of the data lab."""
    for k, (n, m, u) in MEANS.items():
        assert len(GROUP[k]) == n and round(mean(GROUP[k])[1], 1) == u and abs(mean(GROUP[k])[0] - m) < 0.0501
    hyd = [r["f"] for r in ROWS if "hydrogen" in r["kind"]]
    vac = [r["f"] for r in ROWS if "vacuum" in r["kind"]]
    (a, ua), (b, ub) = mean(hyd), mean(vac)
    assert (len(hyd), len(vac)) == (15, 16) and round(a, 1) == 96487.0 and round(b, 1) == 96485.5
    assert round(ua, 1) == 0.5 and round(ub, 1) == 0.4 and round(a - b, 1) == 1.5 and round((ua ** 2 + ub ** 2) ** 0.5, 1) == 0.6
    assert [r["n"] for r in ROWS if abs(r["q"] - r["it"]) > 0.006] == [18, 27]
    assert [round(ROWS[n - 1]["q"] - ROWS[n - 1]["it"], 2) for n in (18, 27)] == [0.03, -0.05]
    every = [r["f"] for r in ROWS]
    assert round(st.mean(every), 1) == 96486.2 and round(mean(every)[1], 1) == 0.3 and round(st.stdev(every), 1) == 1.8
    third = ROWS[2]                                                          # run 3 had the most grains
    assert third["sed"] == max(r["sed"] for r in ROWS) and round(third["sed"], 2) == 0.77
    assert round(third["q"] * M_AG / (third["m"] + third["sed"]), -2) == 81300
    x = [r["sed"] / r["m"] for r in ROWS]
    assert abs(st.correlation(x, every)) < 0.1 and round(max(x), 2) == 0.19
    assert max(every) == ROWS[16]["f"] and min(every) == ROWS[17]["f"]
    assert round(max(every), 1) == 96491.0 and round(min(every), 1) == 96482.0
    first, last = ROWS[23], ROWS[8]
    assert round(first["q"] * M_AG / first["m"], 1) == 96484.7 and round(last["q"] * M_AG / last["m"], 1) == 96485.4


_test()


@figure("p2-12-data-five-kinds", size=(FULL, 2.7), kind="graph",
        alt="Five rows of points on one scale of the Faraday constant from 96,480 to 96,493 coulombs per mole. Three rows are "
            "silver that was heated in hydrogen. Their means are 96,486.9, 96,487.7 and 96,486.6. Two rows are silver that "
            "was heated in vacuum, with the means 96,485.4 and 96,485.6. Each mean has a bar for its standard error. A line "
            "marks the value of today, 96,485.33. All three means of hydrogen lie to the right of it by more than one.")
def kinds(c):
    f = ph.Frame(c, (96480, 96493), (0, 5), box=(0, 0, 8.6, 4.5))
    c.arrow((0, 0), (9.0, 0), width=0.9)
    for v in range(96480, 96493, 2):
        x = f(v, 0)[0]
        c.segment((x, 0), (x, -0.08), width=0.8)
        c.text((x, -0.32), f"{v:,}", size="footnotesize")
    c.text((4.3, -0.85), "$F$ in C/mol")
    c.segment(f(F, 0), f(F, 5.05), width=1.1)
    c.text(f(F, 5.3), "today", pos="center")
    for i, (k, name) in enumerate(KINDS):
        y = f(0, 4.55 - i)[1]
        warm = "hydrogen" in k
        colour = "#A4492A" if warm else "accent"
        c.text((-0.25, y), name, pos="left", gap=0, color=colour)
        for v in GROUP[k]:
            c.circle((f(v, 0)[0], y + 0.12), 0.08, n=24, width=0.9, color=colour, fill="white")
        m, u = mean(GROUP[k])
        x0, x1, xm = f(m - u, 0)[0], f(m + u, 0)[0], f(m, 0)[0]
        c.segment((x0, y - 0.2), (x1, y - 0.2), width=1.6, color=colour)
        c.path([(xm, y - 0.32), (xm + 0.1, y - 0.2), (xm, y - 0.08), (xm - 0.1, y - 0.2)], closed=True, color=None, fill=colour)
        c.text((9.1, y), f"{m:,.1f} ± {u:.1f}", pos="right", gap=0, color=colour)
