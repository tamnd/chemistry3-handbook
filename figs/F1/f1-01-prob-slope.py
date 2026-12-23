"""F1, Chapter 1, fig:uni-prob-slope. The absorbance of a blue dye against its mass in one litre, with a triangle to read."""

from _f1_01 import NUMBER, UNIT, WHOLE

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

EPSILON, MOLAR = 1.30e5, 792.8                 # L/(mol cm), g/mol
SLOPE = EPSILON / MOLAR / 1000                 # L/mg for a cell of 1 cm
ERRORS = (0.008, -0.009, 0.005, 0.010, -0.011, 0.004)
assert round(SLOPE, 3) == 0.164


@figure("f1-01-prob-slope", size=(FULL, 2.6), kind="graph",
        alt="The absorbance A from 0 to 1.2 against the concentration in milligrams per litre from 0 to 7. Six points lie near a straight line "
            "through the origin. A triangle under the line goes from 1 to 6 milligrams per litre, with a rise of 0.82.")
def prob_slope(c):
    c.fixed = 1.0
    f = ph.Frame(c, (0, 7), (0, 1.2), box=(0, 0, 9.6, 4.6))
    f.axes("", "", xticks=[0, 1, 2, 3, 4, 5, 6, 7], yticks=[0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2])
    c.text((9.95, 0), r"$c/(\mathrm{mg/L})$", pos="right", gap=0)
    c.text((0.15, 5.0), "$A$", pos="right", gap=0)
    f.curve(lambda x: SLOPE * x, 0, 7, color=WHOLE)
    a, b = f(1, SLOPE), f(6, 6 * SLOPE)
    c.segment(a, (b[0], a[1]), color=UNIT, width=1.2)
    c.segment((b[0], a[1]), b, color=UNIT, width=1.2)
    c.text(((a[0] + b[0]) / 2, a[1] - 0.3), "from 1 to 6", pos="center", color=UNIT)
    c.text((b[0] + 0.15, (a[1] + b[1]) / 2), "0.82", pos="right", gap=0, color=UNIT)
    for x, e in zip((1, 2, 3, 4, 5, 6), ERRORS, strict=True):
        c.circle(f(x, SLOPE * x + e), 0.1, fill=NUMBER, color="none")
