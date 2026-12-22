"""P2, Chapter 6, fig:fas-blind-prediction. The line of five warm points foretells the sixth at 0 °C within 5 percent."""

import math

import numpy as np
from _p2_06 import K_1921, MARK, N2O5, T_1921, ZERO_C

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

WARM = T_1921 > ZERO_C + 1
X, Y = 1000 / T_1921, np.log(K_1921)
FIT = pl.linear_fit(X[WARM], Y[WARM])
COLD = 1000 / ZERO_C
FORETOLD = 1e7 * math.exp(FIT(COLD))                   # in 10^-7 per s
MEASURED = 1e7 * K_1921[~WARM][0]
# The standard error of a new point at 0 °C, in ln k: the error of the line there, and the scatter of the points.
_s2 = ((Y[WARM] - FIT(X[WARM])) ** 2).sum() / 3
ERR = math.sqrt(_s2 + _s2 / 5 + (FIT.slope_err * (COLD - X[WARM].mean())) ** 2)
assert WARM.sum() == 5 and round(FORETOLD, 1) == 7.5 and round(MEASURED, 1) == 7.9
assert round(math.exp(ERR), 2) == 1.08 and round(MEASURED / FORETOLD, 2) == 1.05


@figure("p2-06-blind-prediction", size=(FULL, 2.7), panels=2, ratios=(5, 2), aspect="auto", share=False, kind="graph",
        alt="Two graphs. Left: five points between 25 and 65 degrees on a falling line, which goes on as a dashed line "
            "to 0 degrees, where a sixth point lies on it. Right: the rate constant at 0 degrees, 7.5 foretold with "
            "its error bar and 7.9 measured, inside the bar.")
def blind_prediction(c):
    a, b = c
    xs = (2.9, 3.1, 3.3, 3.5, 3.7)
    ks = range(-7, -1)
    pl.plot_frame(a, 2.9, 3.75, math.log(3e-7), math.log(1.2e-2), x="1000/T", y="k", xunit="K^{-1}", yunit="s^{-1}",
                  xticks=xs, yticks=[k * math.log(10) for k in ks if k > -7],
                  yticklabels=[f"10^{{{k}}}" for k in ks if k > -7])
    edge = X[WARM].max() + 0.02
    a.curve([(x, FIT(x)) for x in (2.93, edge)], color=MARK, width=1.4)
    a.curve([(x, FIT(x)) for x in (edge, 3.72)], color=MARK, width=1.1, dash="dashed")
    for x, y, warm in zip(X, Y, WARM, strict=True):
        if warm:
            a.point((x, y), color=N2O5, r=2.4)
            a.text((x, y), f"{1000 / x - ZERO_C:.0f} °C", pos="above right", tick=True, gap=2.5)
    a.point((COLD, Y[~WARM][0]), color=N2O5, r=2.4)
    a.text((COLD, Y[~WARM][0]), "0 °C", pos="above right", tick=True, gap=2.5)
    a.text((3.33, math.log(2.2e-3)), "the line of the five", pos="right", color=MARK, gap=0)
    a.caption = "five points and their line"
    b.view(0, 3, 6, 9)
    pl.plot_frame(b, 0, 3, 6, 9, x="", y=r"10^7\,k", yunit="s^{-1}", xticks=[], yticks=(6, 7, 8, 9))
    b.path([(0.8, FORETOLD * math.exp(-ERR)), (0.8, FORETOLD * math.exp(ERR))], color=MARK, width=1.2)
    for s in (-1, 1):
        b.path([(0.68, FORETOLD * math.exp(s * ERR)), (0.92, FORETOLD * math.exp(s * ERR))], color=MARK, width=1.2)
    b.point((0.8, FORETOLD), color=MARK, r=2.6, hollow=True)
    b.point((2.1, MEASURED), color=N2O5, r=2.6)
    b.label((0.8, 6.55), f"{FORETOLD:.1f}", pos="center", color=MARK)
    b.text((0.8, 6.25), "foretold", pos="center", color=MARK)
    b.label((2.1, 7.45), f"{MEASURED:.1f}", pos="center", color=N2O5)
    b.text((2.1, 7.15), "measured", pos="center", color=N2O5)
    b.caption = "at 0 °C"
