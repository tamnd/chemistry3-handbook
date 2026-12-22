"""F3, Chapter 5, fig:bud-lab-result. The two liquids of the simulated run, each by itself and as a ratio."""

from _f3_05 import JUG_SALT_ALONE, JUG_TEN, MEAN, READ, RHO_RATIO, RHO_SALT, RHO_WATER, U_RATIO, WATER, across, held

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

assert RHO_WATER * (1 + JUG_TEN / 100) > RHO_SALT * (1 - JUG_SALT_ALONE / 100)
assert (RHO_RATIO - WATER[20]) / (U_RATIO * RHO_RATIO / 100) > 6


@figure("f3-05-lab-result", size=(FULL * 0.9, 1.6), panels=2, cols=2, aspect="auto", kind="graph",
        alt="Two panels with an axis of density from 0.98 to 1.06 grams in a millilitre. First: water at 1.004 with 0.017 on each side, salt water at "
            "1.037 with 0.017, and the ranges touch. Second: water as a dashed line at its known value 0.998, and salt water at 1.031 with a "
            "short range of 0.005.")
def lab_result(cs):
    for c, words in zip(cs, ("each by itself", "the ratio"), strict=True):
        f = ph.Frame(c, (0.977, 1.063), (-0.6, 4.4))
        across(c, f, 0.98, 1.06, (0.98, 1.00, 1.02, 1.04, 1.06), "{:.2f}", "density, in g/mL", y=1.0, dy=0.15, down=0.6, below=1.4)
        if words == "the ratio":
            held(c, f, RHO_RATIO, U_RATIO * RHO_RATIO / 100, 2.0, MEAN, cap=0.2)
            c.text(f(RHO_RATIO, 2.7), "salt water", color=MEAN)
            c.segment(f(WATER[20], 1.0), f(WATER[20], 3.6), color=READ, width=1.3, dash="dashed")
            c.text(f(WATER[20], 4.0), "water, by the table", color=READ)
        else:
            held(c, f, RHO_WATER, JUG_TEN * RHO_WATER / 100, 3.2, READ, cap=0.2)
            held(c, f, RHO_SALT, JUG_SALT_ALONE * RHO_SALT / 100, 2.0, MEAN, cap=0.2)
            c.text(f(RHO_WATER, 3.9), "water", color=READ)
            c.text(f(RHO_SALT, 2.7), "salt water", color=MEAN)
        c.caption = words
