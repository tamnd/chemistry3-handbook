"""P5, Chapter 7, fig:ram-lab-lines. The strong teeth of nitrogen against J + 3/2, with the line through zero."""

from _p5 import STRUT, TURN, measured, page, says
from _p5_07 import teeth

from chb.figlib import figure

SHIFTS, FIRST = teeth("N2"), 6
X = [FIRST + 2 * k + 1.5 for k in range(len(SHIFTS))]
SLOPE = sum(x * y for x, y in zip(X, SHIFTS, strict=True)) / sum(x * x for x in X)
assert round(SLOPE / 4, 3) == 1.977 and max(abs(y - SLOPE * x) for x, y in zip(X, SHIFTS, strict=True)) < 0.4


@figure("p5-07-data-lines-of-rasetti", size=(5.3, 2.9), kind="graph",
        alt="A graph of the shift against J plus three halves. Five measured points for J equal to 6, 8, 10, 12 and 14 lie from 59 to 122 on a straight line that starts at zero. A dashed piece of the line has no points: these teeth are covered by the lamp. The slope is 7.91, four times 1.98.")
def lines(c):
    page(c, 5.3, 2.9)
    fx, fy = lambda x: 1.8 + 0.6 * x, lambda s: 1.3 + s / 140 * 5.4
    c.segment((fx(0), fy(0)), (fx(18), fy(0)), width=0.8)
    c.segment((fx(0), fy(0)), (fx(0), fy(140)), width=0.8)
    for t in range(0, 19, 2):
        c.segment((fx(t), fy(0)), (fx(t), fy(0) - 0.1), width=0.8)
        c.text((fx(t), fy(0) - 0.12), STRUT + str(t), pos="below", size="small", gap=0)
    for s in range(0, 141, 20):
        c.segment((fx(0), fy(s)), (fx(0) - 0.1, fy(s)), width=0.8)
        c.text((fx(0) - 0.14, fy(s)), STRUT + str(s), pos="left", size="small", gap=0)
    c.text((fx(9), 0.75), r"\strut $J + \frac{3}{2}$", pos="below", size="small", gap=0)
    c.text((fx(0) + 0.15, 7.0), STRUT + "Raman shift in cm$^{-1}$", pos="right", size="small", gap=0)
    c.segment((fx(0), fy(0)), (fx(6.8), fy(6.8 * SLOPE)), color=TURN, width=1.4, dash="dashed")
    c.segment((fx(6.8), fy(6.8 * SLOPE)), (fx(17), fy(17 * SLOPE)), color=TURN, width=1.6)
    measured(c, [(fx(x), fy(y)) for x, y in zip(X, SHIFTS, strict=True)], r=0.09)
    for k, (x, y) in enumerate(zip(X, SHIFTS, strict=True)):
        c.text((fx(x), fy(y)), rf"\strut $J = {FIRST + 2 * k}$", pos=-35, size="small", gap=4)
    c.text((fx(4.6), fy(24)), STRUT + "these teeth are covered by the lamp", pos="right", size="small", color="mutedtext", gap=0)
    c.text((fx(3), fy(105)), rf"\strut slope {SLOPE:.2f} $= 4\tilde B$", pos="right", color=TURN, gap=0)
    c.text((fx(3), fy(92)), rf"\strut $\tilde B = {SLOPE / 4:.2f}$ cm$^{{-1}}$", pos="right", color=TURN, gap=0)
    says(c, 13.2, 0.3, "measured on the print")
