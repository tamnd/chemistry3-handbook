"""A3, Chapter 1, fig:ins-problem-response. The model detector of the chapter and three samples with the readings 0.42, 1.07 and 1.20."""

from _a3 import ANALYTE, DISTURB, page
from _a3_01 import bent, plot
from chb.figlib import WIDE, figure


@figure("a3-01-problem-response", size=(WIDE, 2.75), kind="graph",
        alt="A curve of the reading against the concentration from 0 to 60 milligrams in a litre, on squared paper. It passes 0.42 at 10 and 0.81 at 20, bends, and is "
            "nearly level at 1.2 from 45 on. Three dashed level lines have the names A at 0.42, B at 1.07 and C at 1.20.")
def response(c):
    page(c, WIDE, 2.75)
    f = plot(c, (1.3, 1.35, 9.9, 5.95), (0, 60), (0, 1.4), (0, 10, 20, 30, 40, 50, 60), [k / 5 for k in range(8)], "concentration, mg/L", "reading")
    for x in range(5, 60, 10):
        c.segment(tuple(f(x, 0)), tuple(f(x, 1.4)), color="light", width=0.3, layer=0)
    for k in range(7):
        c.segment(tuple(f(0, 0.1 + 0.2 * k)), tuple(f(60, 0.1 + 0.2 * k)), color="light", width=0.3, layer=0)
    f.curve(bent, 0, 60, color=ANALYTE, width=1.8)
    for name, y in (("A", 0.42), ("B", 1.07), ("C", 1.20)):
        c.segment(tuple(f(0, y)), tuple(f(60, y)), color=DISTURB, width=1.0, dash="dashed")
        c.text((10.15, f(0, y)[1]), name, pos="right", gap=0, color=DISTURB)
