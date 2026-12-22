"""P1, Chapter 3, fig:lim-yield-bar. Aspirin: what the count promised, and what was on the scale."""

from _p1_03 import MARK, bar, molar

from chb.figlib import FULL, figure, tint

PROMISED = 2.00 / molar("C7H6O3") * molar("C9H8O4")
MADE = 2.10
assert round(PROMISED, 2) == 2.61 and round(PROMISED - MADE, 2) == 0.51 and round(MADE / PROMISED, 3) == 0.805

ALT = ("Two bars. Promised: 2.61 g. Made: 2.10 g, 80.5 percent. The gap of 0.51 g is dashed, with three reasons beside it: "
       "never formed, became something else, was left behind.")


@figure("p1-03-yield-bar", size=(FULL, 1.75), alt=ALT, kind="graph")
def yield_bar(c):
    k, x0 = 3.3, 2.0
    c.text((0, 1.95), "promised", pos="right", gap=0)
    c.text((0, 0.55), "made", pos="right", gap=0)
    bar(c, x0, 1.5, x0 + k * PROMISED, 2.4, width=0.9, fill="white")
    c.text((x0 + k * PROMISED / 2, 1.95), "2.61 g")
    bar(c, x0, 0.1, x0 + k * MADE, 1.0, width=0.9, color=MARK, fill=tint(MARK, 0.6))
    c.text((x0 + k * MADE / 2, 0.55), "2.10 g, or 80.5 \\%")
    bar(c, x0 + k * MADE, 0.1, x0 + k * PROMISED, 1.0, width=0.9, dash="dashed")
    c.text((x0 + k * (MADE + PROMISED) / 2, 0.55), "0.51 g", size="footnotesize")
    for i, words in enumerate(("never formed", "became something else", "was left behind")):
        c.text((x0 + k * PROMISED + 0.3, 1.05 - 0.5 * i), words, pos="right", gap=0)
