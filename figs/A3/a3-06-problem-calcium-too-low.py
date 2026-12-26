"""A3, Chapter 6, fig:flm-problem-calcium. The line of standards for calcium, and the reading of a water with phosphate."""

from _a3 import ANALYTE, DISTURB, page
from _a3_06 import words

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

H = 2.7
AT, FULL_READ, LOW = 5, 0.50, 0.38       # mg/L and absorbances of harveyac21atoms
assert round(AT * LOW / FULL_READ, 1) == 3.8


@figure("a3-06-problem-calcium-too-low", size=(WIDE, H), aspect="auto", kind="graph",
        alt="Absorbance against calcium in milligrams in a litre. A straight line goes from 0 to 0.50 at 5. A square at 5 and 0.38 shows the reading of the water with phosphate.")
def calcium(c):
    page(c, WIDE, H)
    f = ph.Frame(c, (0, 6), (0, 0.6), box=(1.5, 1.1, 10.2, 6.1))
    f.axes("", "", "", "", xticks=range(7), yticks=(0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6), grid=True)
    f.curve(lambda x: x * FULL_READ / AT, 0, 5.6, color=ANALYTE, width=1.6)
    for x, y in ((0, 0), (AT, FULL_READ)):
        c.circle(f(x, y), 0.13, n=24, fill=ANALYTE, color=ANALYTE)
    x, y = f(AT, LOW)
    c.polygon([(x - 0.14, y - 0.14), (x + 0.14, y - 0.14), (x + 0.14, y + 0.14), (x - 0.14, y + 0.14)], fill=DISTURB, color=DISTURB)
    words(c, x - 0.35, f(0, 0.545)[1], "standard", pos="left", color=ANALYTE)
    words(c, x - 0.1, y - 0.5, "water with phosphate", color=DISTURB)
    words(c, 5.85, 0.3, "calcium, mg/L", color="mutedtext")
    words(c, 0.2, 6.6, "absorbance", pos="right", color="mutedtext")
