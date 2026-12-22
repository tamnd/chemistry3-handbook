"""F3, Chapter 6, fig:prp-area. A sheet that is 1 percent longer and 2 percent wider. The strips are drawn ten times too wide."""

from _f3_06 import LATER, MEAN, READ, SPREAD, block

from chb.figlib import FULL, figure

assert f"{1.01 * 1.02:.4f}" == "1.0302"


@figure("f3-06-area", size=(FULL * 0.9, 2.2), kind="graph",
        alt="A square with a strip of 1 percent at its right side, a strip of 2 percent on its top, and a small dark corner of 0.02 percent where the "
            "two strips meet.")
def area(c):
    s, a, b = 5.0, 0.5, 1.0
    block(c, 0, 0, s, s, READ, light=0.8)
    block(c, s, 0, a, s, MEAN, light=0.6)
    block(c, 0, s, s, b, SPREAD, light=0.6)
    block(c, s, s, a, b, LATER, light=0.0)
    c.text((s / 2, s / 2 + 0.3), "the sheet")
    c.text((s / 2, s / 2 - 0.4), r"100\%")
    c.text((s / 2, s + b / 2), r"2\% wider", color=SPREAD)
    c.text((s + a + 0.3, s / 2), r"1\% longer", pos="right", gap=0, color=MEAN)
    c.segment((s + a + 0.05, s + b / 2), (s + a + 0.8, s + b / 2), color=LATER, width=0.8)
    c.text((s + a + 0.95, s + b / 2), r"the corner, 0.02\%", pos="right", gap=0, color=LATER)
