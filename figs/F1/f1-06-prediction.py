"""F1, Chapter 6, fig:var-prediction. By how much the two predictions of the lab miss the table of the closed bottle."""

from _f1_06 import CLOSED, HOLD_V, SURF, TILE
from _f1_06e import FIRST, SECOND, TS

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

MISS = [[a - CLOSED[t] for a, t in zip(row, TS, strict=True)] for row in (FIRST, SECOND)]
assert [round(m, 1) for m in (MISS[0][-1], MISS[1][-1], MISS[0][2], MISS[1][2])] == [-23.7, -4.9, -1.8, -1.3]


@figure("f1-06-prediction", size=(WIDE, 2.55), kind="graph",
        alt="The prediction minus the table, in bar, against the temperature from 25 to 65 degrees. With one compressibility the points fall "
            "further and further below zero, to minus 24 bar at 65 degrees. With a compressibility that falls with the pressure they "
            "stay within 7 bar of zero and end at minus 5 bar.")
def prediction(c):
    f = ph.Frame(c, (25, 65), (-25, 5), box=(0, 0, 11.4, 4.9))
    f.axes("", "", "", "", xticks=(25, 35, 45, 55, 65), yticks=(-25, -20, -15, -10, -5, 0, 5))
    c.segment(f(25, 0), f(65, 0), color=HOLD_V, width=1.8)
    for row, color in zip(MISS, (TILE, SURF), strict=True):
        assert min(MISS[1]) > -7
        c.path(f.pts(TS, row), color=color, width=1.5)
        for t, m in zip(TS, row, strict=True):
            f.point(t, m, color=color, r=2.3)
    c.text(f(57, 0), "table", pos="above", color=HOLD_V, halo=True)
    c.text(f(49.5, MISS[0][5]), "one compressibility", pos="below left", color=TILE, halo=True)
    c.text(f(64.5, -2.7), "falling with the pressure", pos="left", color=SURF, halo=True, gap=0)
    c.text((0.1, 5.5), "prediction minus table (bar)", pos="right", gap=0)
    c.text((11.4, -1.15), "temperature (°C)", pos="left", gap=0)
