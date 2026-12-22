"""P2, Chapter 6, fig:fas-spread-of-the-switch. The spread of the switch falls as one over the root of the molecules."""

import math
import os

import numpy as np
from _p2_06 import MARK, ROOT, VITC

from chb.figlib import WIDE, figure
from chb.figlib import physics as pl

D = pl.read_table(os.path.join(ROOT, "sims", "P2", "one-by-one", "out", "spread.csv"))
N, SD, LAW = D["molecules"], D["sd_s"], D["law_sd_s"]
RUNS = 2000
A = float(np.mean(LAW * np.sqrt(N)))                   # s, the spread of a box with one molecule on the line
assert np.all(np.abs(SD / LAW - 1) < 0.03) and np.all(np.abs(LAW * np.sqrt(N) / A - 1) < 0.03)


def log(n, s):
    return math.log10(n), math.log10(s)


@figure("p2-06-spread-of-the-switch", size=(WIDE, 2.7), aspect="auto", kind="graph",
        alt="A graph with two log axes. The spread of the time of the switch falls from 53 seconds in a box with 5 "
            "molecules of vitamin C to 3.4 seconds in a box with 1280. The five points lie on a straight line: four "
            "times as many molecules, one half of the spread.")
def spread_of_the_switch(c):
    xt, yt = (5, 20, 80, 320, 1280), (3, 10, 30, 100)
    pl.plot_frame(c, math.log10(3), math.log10(2300), math.log10(2), math.log10(110), x="N", y="s", yunit="s",
                  xticks=[math.log10(v) for v in xt], yticks=[math.log10(v) for v in yt],
                  xticklabels=[str(v) for v in xt], yticklabels=[str(v) for v in yt])
    c.curve([log(n, A / math.sqrt(n)) for n in (3.6, 1900)], color=MARK, width=1.2)
    c.label(log(260, 9.4), r"s \propto \frac{1}{\sqrt{N}}", pos="above right", color=MARK, gap=3)
    c.path([log(20, SD[1]), log(20, SD[2]), log(80, SD[2])], color="muted", width=0.7, dash="dashed")
    c.label(log(20, math.sqrt(SD[1] * SD[2])), r"\div 2", pos="left", gap=3)
    c.label(log(40, SD[2]), r"\times 4", pos="below", gap=3)
    c.points([log(n, s) for n, s in zip(N, SD, strict=True)], color=VITC, r=2.6)
    c.text(log(5, SD[0]), "5 molecules: 53 s", pos="above right", gap=3, color=VITC)
    c.text(log(1280, SD[4]), "1280: 3.4 s", pos="below left", gap=3, color=VITC)
