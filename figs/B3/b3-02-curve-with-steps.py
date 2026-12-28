"""B3, Chapter 2, fig:dhm-curve-with-steps. The share of open pairs of the gene of insulin in 0.05 mol/L of salt, and its slope, from the model of _b3_02.closed_pairs."""

from _b3 import DNA, WRONG, page
from _b3_01 import plot, words
from _b3_02 import closed_pairs
from _b3_numbers import gene
from chb.figlib import FULL, figure

STEP = 0.2


@figure("b3-02-curve-with-steps", size=(FULL, 3.5), aspect="auto", kind="graph",
        alt="The share of open pairs is near zero at 80 degrees, rises to one third near 89 degrees, stays there for about a degree and then rises to nearly one at 92 degrees. The slope below has a small top at 87, a second one near 88.5 and a high one at 91 degrees.")
def curve_with_steps(c):
    page(c, FULL, 3.5)
    letters = gene()
    share = {k: 1 - float(closed_pairs(letters, 78 + k * STEP).mean()) for k in range(81)}
    if any(abs(share[k] - v) > 0.006 for k, v in ((10, 0.011), (40, 0.076), (50, 0.235), (55, 0.30), (65, 0.62))):
        raise ValueError(f"{[round(share[k], 3) for k in (10, 40, 50, 55, 65)]}")
    ticks = [78, 80, 82, 84, 86, 88, 90, 92, 94]
    at = plot(c, 1.2, 4.35, 11.9, 3.7, (78, 94), (0, 1), ticks, [0, 0.5, 1], "", "share of open pairs", xwords=[""] * 9)
    c.path([at(78 + k * STEP, v) for k, v in share.items()], color=DNA, width=2.2)
    slope = [(78 + (k + 0.5) * STEP, (share[k + 1] - share[k]) / STEP) for k in range(80)]
    low = plot(c, 1.2, 1.15, 11.9, 2.25, (78, 94), (0, 0.4), ticks, [0, 0.2, 0.4], "", "slope, for each degree")
    c.path([low(*p) for p in slope], color=WRONG, width=2.0)
    tops = [slope[k] for k in range(1, 79) if slope[k][1] > slope[k - 1][1] and slope[k][1] >= slope[k + 1][1] and slope[k][1] > 0.03]
    for (t, v), text in zip(tops[-3:], ("first bubble", "it grows", "the rest"), strict=True):
        p = low(t, v)
        c.segment((p[0], p[1] + 0.08), (p[0], at(t, share[min(80, round((t - 78) / STEP))])[1]), color=WRONG, width=0.8, dash="dashed")
    words(c, *low(85.2, 0.13), "first bubble", colour=WRONG)
    words(c, *low(89.4, 0.13), "it grows", colour=WRONG)
    words(c, *low(92.3, 0.33), "the rest", colour=WRONG)
    words(c, 13.1, 0.35, "temperature, °C", "left")
