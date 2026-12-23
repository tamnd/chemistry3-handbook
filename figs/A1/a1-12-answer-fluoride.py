"""A1, Chapter 12, fig:elc-answer-fluoride. From the voltage to the line and down to the concentration."""

from _a1_12 import ANALYTE, RIGHT, STRUT, W, dot, math, page, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

SLOPE, READ = 57.5, 67.0
AT = -3 - (READ - 60.2) / SLOPE
assert f"{10 ** AT:.1e}" == "7.6e-04"


@figure("a1-12-answer-fluoride", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="A part of the line of the fluoride electrode, from 0.0003 to 0.002 mol/L. A level at 67.0 mV with a shaded strip of 1 mV above and below meets the line, and a way goes down to 0.00076 mol/L.")
def answer(c):
    page(c, FULL, 2.7)
    f = ph.Frame(c, (-3.52, -2.68), (40, 90), box=(1.6, 1.1, W - 0.6, 5.9))
    ticks = (3e-4, 4e-4, 5e-4, 6e-4, 7e-4, 8e-4, 9e-4, 1e-3, 2e-3)
    f.axes("", "", xticks=[math.log10(v) for v in ticks], xticklabels=("0.0003", "0.0004", "0.0005", "", "0.0007", "", "", "0.0010", "0.0020"), yticks=range(40, 91, 10))
    c.text((W - 0.6, 0.3), STRUT + "fluoride in mol/L", pos="left", gap=0)
    c.text((1.6, 6.4), "mV", pos="right", gap=0)
    g = lambda x: 60.2 - SLOPE * (x + 3)
    a, b = -3 - (READ + 1 - 60.2) / SLOPE, -3 - (READ - 1 - 60.2) / SLOPE
    c.polygon([f(-3.52, READ - 1), f(b, READ - 1), f(b, 40), f(a, 40), f(a, READ + 1), f(-3.52, READ + 1)], fill=tint(ANALYTE, 0.8), color=None, layer=0)
    c.path(f.fn(g, -3.5, -2.7), color=RIGHT, width=1.7)
    c.path([f(-3.52, READ), f(AT, READ), f(AT, 40)], color=ANALYTE, width=1.3, dash="dashed")
    dot(c, *f(-3, 60.2), RIGHT, 0.13)
    c.text(f(-3, 60.2), STRUT + "standard: 60.2 mV", pos="above right", gap=5, color=RIGHT)
    dot(c, *f(AT, READ), ANALYTE, 0.13)
    c.text(f(-3.5, READ + 1), STRUT + r"67.0 mV $\pm$ 1 mV", pos="above right", gap=4, color=ANALYTE)
    c.text(f(b, 44), STRUT + r"$7.6 \times 10^{-4}$ mol/L", pos="right", gap=6, color=ANALYTE)
