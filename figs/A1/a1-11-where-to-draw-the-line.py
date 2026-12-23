"""A1, Chapter 11, fig:cal-draw-line. A line at three widths above the blank, and a glass that holds exactly the limit."""

import math

from _a1_11 import ANALYTE, STRUT, TITRANT, WATER, WRONG, page, plot, tint

from chb.figlib import FULL, figure

LINE, GLASS = 3.0, 3.0                                       # in widths of the blank
OVER = lambda z: math.erfc(z / math.sqrt(2)) / 2
assert round(100 * OVER(LINE), 2) == 0.13 and round(1 / OVER(LINE), -1) == 740 and OVER(GLASS - LINE) == 0.5
G = lambda m: lambda x: math.exp(-(x - m) ** 2 / 2)


def part(f, m, x0, x1, fill):
    xs = [x0 + (x1 - x0) * k / 50 for k in range(51)]
    f.c.polygon([tuple(f(x0, 0)), *[tuple(f(x, G(m)(x))) for x in xs], tuple(f(x1, 0))], fill=fill, color=None)


@figure("a1-11-where-to-draw-the-line", size=(FULL, 2.45), aspect="auto", kind="graph",
        alt="Two hills, a grey one of the blank at 0 and a blue one of a glass with 0.072 milligrams per litre at 3 widths. An upright line stands at 3. The tiny part of the grey hill to its right is 0.13 percent false alarms. "
            "The half of the blue hill to its left is red and is 50 percent misses.")
def line(c):
    page(c, FULL, 2.45)
    f = plot(c, (0.6, 1.25, 13.0, 5.0), (-3.6, 7), (0, 1.15), (-3, 0, 3, 6), (), "signal, counted in widths of the blank", "how often")
    part(f, 0, -3.6, LINE, tint(WATER, 0.75))
    part(f, GLASS, LINE, 7, tint(ANALYTE, 0.75))
    part(f, GLASS, -0.6, LINE, tint(WRONG, 0.6))
    part(f, 0, LINE, 4.2, WRONG)
    f.curve(G(0), -3.6, 4.2, color=WATER, width=2.0)
    f.curve(G(GLASS), -0.8, 7, color=ANALYTE, width=2.0)
    c.segment(tuple(f(LINE, 0)), tuple(f(LINE, 1.2)), color=TITRANT, width=2.2)
    c.text(tuple(f(LINE, 1.2) + (0, 0.3)), STRUT + "the line", color=TITRANT)
    c.text(tuple(f(-1.3, 0.6)), STRUT + "blank", pos="left", color=WATER)
    c.text(tuple(f(4.2, 0.75)), STRUT + "0.072 mg/L", pos="right", color=ANALYTE)
    c.text(tuple(f(2.15, 0.2)), STRUT + r"50 \%", color=WRONG)
    c.text(tuple(f(1.55, 1.02)), STRUT + "misses", color=WRONG)
    c.arrow(tuple(f(1.7, 0.93)), tuple(f(2.15, 0.5)), color=WRONG, width=1.0)
    c.text(tuple(f(5.0, 0.36)), STRUT + r"false alarms, 0.13 \%", pos="right", color=WRONG)
    c.arrow(tuple(f(4.95, 0.34)), tuple(f(3.15, 0.02)), color=WRONG, width=1.0)
