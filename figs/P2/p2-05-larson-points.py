"""P2, Chapter 5, fig:far-larson-points. The percentages of 1923 and the curves with the constant of 10 atm."""

from _p2_05 import BACKWARD, part_ammonia
from _p2_05_lab import OWN, PERCENT

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

SHOWN = (350, 375, 400, 450, 500)


@figure("p2-05-larson-points", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="Percent of ammonia against the pressure from 0 to 100 atmospheres for 350, 375, 400, 450 and 500 degrees Celsius. Each "
            "curve starts at zero, rises and bends down. The points at 10 atmospheres lie on the curves. The points at 100 "
            "atmospheres lie above them, by 1.7 at 375 degrees and by 0.4 at 500 degrees.")
def larson_points(c):
    pl.plot_frame(c, 0, 110, 0, 35, x="p", y="", xunit="atm", xticks=(0, 10, 30, 50, 100), yticks=(0, 5, 10, 15, 20, 25, 30, 35))
    c.text((0, 35), "percent of ammonia", pos="above right", gap=12)
    for t in SHOWN:
        end = 50 if t == 350 else 100
        c.curve([(p, 100 * part_ammonia(OWN[t, 10], p)) for p in [0.01] + [end * i / 80 for i in range(1, 81)]], color="accent")
        for (at, p), y in PERCENT.items():
            if at == t:
                c.point((p, y), r=2.3, color=BACKWARD)
        c.text((end, PERCENT[t, end]), f"{t} °C", pos="right", gap=6)
