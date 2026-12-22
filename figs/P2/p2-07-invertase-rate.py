"""P2, Chapter 7, fig:cat-invertase-rate. The rate at the start of the five runs of 1913 against the sugar, and the misses.

A rate at the start is the slope at zero of a t + b t^2 through the points of a run up to 80 percent split; its bar is one
standard error of this slope. The curve is not fitted to these points: it is the law of 1913 with its own two numbers."""

from _p2_07 import KM, RED, RMAX, SUGARS, YEAST, busy, runs, start_rate

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

DATA = runs(pl.read_table("data/P2/michaelis-menten-1913/extract/time-courses.csv"))
RATE = {name: start_rate(*DATA[name], float(name)) for name in SUGARS}
assert [round(RATE[n][0], 2) for n in SUGARS] == [0.45, 0.57, 0.68, 0.66, 0.67], RATE
MISS = {n: RATE[n][0] - RMAX * busy(float(n)) for n in SUGARS}
assert max(abs(m) for m in MISS.values()) < 0.06


@figure("p2-07-invertase-rate", size=(FULL, 3.0), kind="graph",
        alt="Two graphs one above the other against the sugar in mmol/L. Above: the rate at the start, about 0.45, 0.57, 0.68, "
            "0.66 and 0.67 mmol per litre and minute at 20.8, 41.6, 83, 166.7 and 333, with a curve that rises steeply and "
            "levels off below 0.76. Below: the differences from the curve, up to 0.06, positive at the left and negative at the right.")
def invertase_rate(c):
    top = pl.Frame(c, (0, 350), (0, 0.8), box=(0, 1.35, 5.0, 3.05))
    low = pl.Frame(c, (0, 350), (-0.08, 0.08), box=(0, 0, 5.0, 0.8))
    ticks = (0, 100, 200, 300)
    top.axes("", "r", "", "mmol/(L\\,min)", xticks=ticks, yticks=(0, 0.2, 0.4, 0.6, 0.8), xticklabels=("", "", "", ""), over=0.18)
    low.axes(r"[\mathrm{S}]", r"\mathrm{point} - \mathrm{curve}", "mmol/L", "", xticks=ticks, yticks=(-0.05, 0, 0.05), over=0.18)
    c.segment(low(0, 0), low(350, 0), color=YEAST, width=1.0)
    c.segment(top(0, RMAX), top(350, RMAX), color="muted", width=0.7, dash="dashed")
    c.label(top(350, RMAX), r"r_\mathrm{max}", pos="right", gap=4, color="muted")
    top.curve(lambda s: RMAX * s / (KM + s), color=YEAST)
    x = [float(n) for n in SUGARS]
    bars = [RATE[n][1] for n in SUGARS]
    top.errorbars(x, [RATE[n][0] for n in SUGARS], yerr=bars, color=RED)
    low.errorbars(x, [MISS[n] for n in SUGARS], yerr=bars, color=RED)
