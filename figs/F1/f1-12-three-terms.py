"""F1, Chapter 12, fig:apx-three-terms. The three terms of the equation of a weak acid as bars, at three concentrations."""

from _f1_12 import EXACT, SHORT
from _f1_12c import KA, split

from chb.figlib import FULL, figure, tint

CASES = ((1, "1 mol/L"), (0.001, "0.001 mol/L"), (1e-6, "0.000001 mol/L"))
PARTS = [split(KA, c) for c, _ in CASES]
assert [round(100 * f, 1) for f in PARTS] == [0.4, 12.3, 94.8]
X, WIDE = 6.0, 14.0


@figure("f1-12-three-terms", size=(FULL, 2.55), kind="drawing",
        alt="Three pairs of bars, for 1, 0.001 and 0.000001 mol per litre. The lower bar of each pair is K a times c and always has the same length. The "
            "upper bar is h squared and K a times h end to end. The second part is 0.4 percent, 12 percent and 95 percent of the whole.")
def three_terms(c):
    for k, ((_, words), f) in enumerate(zip(CASES, PARTS)):
        y = 6.6 - 3.0 * k
        c.text((0, y), words, pos="right", gap=0)
        cut = X + WIDE * (1 - f)
        for a, b, y0, col in ((X, cut, y + 0.1, EXACT), (cut, X + WIDE, y + 0.1, SHORT), (X, X + WIDE, y - 0.95, "#8B9298")):
            c.polygon([(a, y0), (b, y0), (b, y0 + 0.85), (a, y0 + 0.85)], fill=tint(col, 0.65), color=col, width=1.0)
        if f < 0.9:
            c.label(((X + cut) / 2, y + 0.52), "h^2", pos="center")
        else:
            c.label((X, y + 0.52), "h^2", pos="left", gap=3, color=EXACT)
        if f > 0.05:
            c.label(((cut + X + WIDE) / 2, y + 0.52), r"K_\mathrm{a}h", pos="center")
        else:
            c.label((X + WIDE, y + 0.52), r"K_\mathrm{a}h", pos="right", gap=3, color=SHORT)
        c.label((X + WIDE / 2, y - 0.52), r"K_\mathrm{a}c", pos="center")
