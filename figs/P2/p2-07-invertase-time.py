"""P2, Chapter 7, fig:cat-invertase-time. Michaelis and Menten 1913: sugar split against time at five concentrations.

The curves are the law of 1913 with its four constants, followed in small steps: the two products sit on the enzyme too."""

import numpy as np
from _p2_07 import K_FRU, K_GLU, KM, RED, RMAX, SUGARS, YEAST, runs

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

DATA = runs(pl.read_table("data/P2/michaelis-menten-1913/extract/time-courses.csv"))


def course(s0, minutes, dt=0.25):
    out, p = [(0.0, 0.0)], 0.0
    for i in range(1, int(minutes / dt) + 1):
        def f(p):
            return RMAX * (s0 - p) / (s0 - p + KM * (1 + p / K_FRU + p / K_GLU))
        p += dt * f(p + dt / 2 * f(p))
        out.append((i * dt, p))
    return out


LAW = {name: course(float(name), DATA[name][0][-1] + 6) for name in SUGARS}
for _name in SUGARS:                                   # the curves pass within 9 percent of the sugar of each point
    _t, _p = zip(*LAW[_name], strict=True)
    off = [abs(np.interp(t, _t, _p) - p) / float(_name) for t, p in zip(*DATA[_name], strict=True)]
    assert max(off) < 0.09, (_name, max(off))


@figure("p2-07-invertase-time", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Graph of the cane sugar split, in mmol/L, against time in minutes for five concentrations of sugar at the start: "
            "20.8, 41.6, 83, 166.7 and 333 mmol/L. The two highest runs start nearly together and stay nearly straight. The two "
            "lowest bend early, because their sugar runs out. A curve goes through the points of each run.")
def invertase_time(c):
    pl.plot_frame(c, 0, 220, 0, 80, x="t", xunit="min", y=r"\mathrm{sugar\ split}", yunit="mmol/L",
                  xticks=(0, 50, 100, 150, 200), yticks=(0, 20, 40, 60, 80))
    hollow = {"20.8": True, "41.6": False, "83": True, "166.7": False, "333": True}
    for name in SUGARS:
        c.curve(LAW[name], color=YEAST, width=1.1)
        for t, p in zip(*DATA[name], strict=True):
            c.point((t, p), color=RED if hollow[name] else "ink", hollow=hollow[name], r=2.0)
        c.text(LAW[name][-1], name + (" mmol/L" if name == "333" else ""), pos="right", gap=4)
