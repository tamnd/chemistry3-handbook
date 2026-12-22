"""P2, Chapter 6, fig:fas-lab-first-plots. The first two graphs of the home lab, from simulated times."""

import math

import numpy as np
from _p2_06 import IODIDE, KERR, MARK, VITC, nine
from _p2_06_lab import SCATTER, glasses, own_row

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

A, B = glasses(1, 2, 3, 4, 11), glasses(1, 5, 6, 7, 11)
TIME = pl.linear_fit(A["c0_mM"], A["simulated_2019_reading_s"])
X = np.log10(B["m0_mM"])
RATE = {law: pl.linear_fit(X, np.log10(B["r" + law])) for law in ("2019", "2025")}
assert {law: round(f.slope, 2) for law, f in RATE.items()} == {"2019": 2.07, "2025": 1.07}       # as on the lab page
ZERO = -TIME.intercept / TIME.slope                    # mmol/L, where the line meets the axis; the program had 1.58
assert 1.4 < ZERO < 1.6
PART = KERR["part"] == 1
M0, C0, TS, _ = nine()                                 # the measured mixtures of 2019, in mol/L and s
GREY = "#8A8F98"


@figure("p2-06-lab-first-plots", size=(FULL, 3.4), kind="graph",
        alt="Two graphs with simulated times of the home lab, with error bars of 10 percent, and empty boxes below for "
            "your own times. Left: the switch time against the vitamin C, on a line that meets the axis at 1.5 millimoles "
            "per litre. The measured times of 2019, in grey, are shorter. Right: the rate against the iodide on two log "
            "axes. The law of 2019 gives a line with the slope 2.07, the law of 2025 one with the slope 1.07.")
def lab_first_plots(c):
    f = pl.Frame(c, (0, 8), (0, 900), box=(0, 0, 12, 11))
    f.axes("", r"t_\mathrm{s}", yunit="s", xticks=range(0, 8, 2), yticks=range(0, 901, 300), over=(0.4, 0.6))
    f.fit_line(TIME, ZERO, 7.3, color=MARK, width=1.3)
    c.points(f.pts(1000 * KERR["c0_mol_per_L"][PART], KERR["mean_s"][PART]), color=GREY, r=2.0)
    ts = A["simulated_2019_reading_s"]
    f.errorbars(A["c0_mM"], ts, yerr=SCATTER * ts, color=VITC, r=2.2, hollow=True)
    c.label((12.4, -1.5), r"c_0\ (\mathrm{mmol/L})", pos="left", gap=0)
    c.text(f(3.4, 60), "2019, measured", pos="right", color=GREY, gap=0)
    c.text(f(0.3, 840), "simulated", pos="right", color=VITC, gap=0)
    own_row(c, 0, 12, -5.6, 1.35, (1, 2, 3, 4, 11), ("glass", "your $t_\\mathrm{s}$"))

    xt, yt = (4, 6, 8, 12), (2, 5, 10, 20, 50, 100, 200)
    g = pl.Frame(c, (math.log10(3), math.log10(14.5)), (math.log10(2), math.log10(200)), box=(17.2, 0, 27.2, 11))
    g.axes("", "r", yunit=r"\text{µmol/(L\,s)}", xticks=[math.log10(v) for v in xt],
           xticklabels=[str(v) for v in xt], yticks=[math.log10(v) for v in yt], yticklabels=[str(v) for v in yt],
           over=(0.4, 0.6))
    c.points(g.pts(np.log10(1000 * M0), np.log10(1e6 * C0 / TS)), color=GREY, r=2.0)
    for law, fit in RATE.items():
        line = pl.Fit(fit.slope, fit.intercept + 3, 0.0, 0.0, 0.0, 0)
        g.fit_line(line, math.log10(3.8), math.log10(9.2), color=MARK, width=1.3)
        g.errorbars(X, np.log10(1000 * B["r" + law]), yerr=np.full(5, SCATTER / math.log(10)), color=IODIDE, r=2.2, hollow=True)
        end = g(math.log10(9.2), line(math.log10(9.2)))
        end = end + (0.2, 0.6 if law == "2025" else -0.4)
        c.text(end, "law of " + law, pos="right", color=IODIDE, gap=2)
        c.text(end - (0, 1.1), f"slope {fit.slope:.2f}", pos="right", color=MARK, gap=2)
    c.label((27.6, -1.5), r"m_0\ (\mathrm{mmol/L})", pos="left", gap=0)
    c.text(g(math.log10(3.15), math.log10(145)), "simulated", pos="right", color=IODIDE, gap=0)
    own_row(c, 17.2, 27.2, -5.6, 1.35, (1, 5, 6, 7, 11), ("glass", "your $r$"))
