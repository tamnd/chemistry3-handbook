"""P2, Chapter 13, fig:sea-hot-seasons. The distance of the pH from its line and the temperature, month by month."""

from _p2_13 import ACID, HOT, MARK, YEARS, column, line

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

MONTH = [int(r["date"][5:7]) for r in HOT]
REST = line(YEARS, column("ph"))[3]
WARM = column("temperature_c")


def mean(values, m):
    v = [x for x, k in zip(values, MONTH) if k == m]
    return sum(v) / len(v)


PH = [mean(REST, m) for m in range(1, 13)]
TEMP = [mean(WARM, m) for m in range(1, 13)]
assert 0.0140 < max(PH) < 0.0146 and PH.index(max(PH)) == 2 and round(min(PH), 3) == -0.017 and PH.index(min(PH)) == 8
assert round(min(TEMP), 1) == 23.5 and round(max(TEMP), 1) == 26.7


@figure("p2-13-hot-seasons", size=(FULL, 2.9), kind="graph", aspect="auto",
        alt="Two graphs with the months across. Left: the pH lies above its line from December to April, by up to 0.014, and below it from "
            "June to October, by up to 0.017 in September. Right: the temperature goes the other way, from 23.5 degrees in "
            "February to 26.7 in September.")
def hot_seasons(c):
    names = "J F M A M J J A S O N D".split()
    f = pl.Frame(c, (0, 13), (-0.05, 0.05), box=(1.3, 0.4, 7.0, 4.9))
    f.axes("", "\\text{pH, distance from the line}", xticks=range(1, 13), xticklabels=[""] * 12, yticks=(-0.04, -0.02, 0, 0.02, 0.04))
    c.points([f(m + 0.22, e) for m, e in zip(MONTH, REST)], color="muted", r=0.9)
    c.segment(f(0, 0), f(13, 0), width=0.6)
    c.path([f(m, v) for m, v in enumerate(PH, 1)], color=MARK, width=1.6)
    c.points([f(m, v) for m, v in enumerate(PH, 1)], color=MARK, r=2.6)
    g = pl.Frame(c, (0, 13), (22, 28), box=(8.8, 0.4, 14.5, 4.9))
    g.axes("", "\\text{temperature}", yunit="°C", xticks=range(1, 13), xticklabels=[""] * 12, yticks=(22, 24, 26, 28))
    c.points([g(m + 0.22, e) for m, e in zip(MONTH, WARM)], color="muted", r=0.9)
    c.path([g(m, v) for m, v in enumerate(TEMP, 1)], color=ACID, width=1.6)
    c.points([g(m, v) for m, v in enumerate(TEMP, 1)], color=ACID, r=2.6)
    for h in (f, g):
        for m, n in enumerate(names, 1):
            c.text(h(m, h.yr[0]), n, pos="below", gap=3, tick=True)
