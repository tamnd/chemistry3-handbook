"""P5, Chapter 7, fig:ram-lab-odd-even. The teeth of oxygen with three sets of numbers, each with its own best line."""

import numpy as np
from _p5 import GREY, RIGHT, STRUT, TURN, WRONG, cross, hook, measured, page, says
from _p5_07 import MINUS, teeth

from chb.figlib import figure

SHIFTS = teeth("O2")
FITS = {j: tuple(float(v) for v in np.polyfit([j + 2 * k + 1.5 for k in range(len(SHIFTS))], SHIFTS, 1)) for j in (4, 5, 6)}
assert round(FITS[6][1], 1) == -5.2 and abs(FITS[5][1]) < 1.0


@figure("p5-07-data-odd-and-even", size=(5.3, 3.1), kind="graph",
        alt="Three graphs side by side with the same ten points of oxygen, from 38 to 141. With the first number 4 the best straight line cuts the axis over zero, at plus 6. With the first number 5 it goes through zero. With 6 it cuts the axis under zero, at minus 5. The first and the third have a cross, the second a hook.")
def three(c):
    page(c, 5.3, 3.1)
    for k, (first, (slope, cut)) in enumerate(FITS.items()):
        x0 = 1.5 + 4.05 * k
        fx, fy = lambda x, x0=x0: x0 + x / 28 * 3.55, lambda s: 1.8 + s / 160 * 4.6
        good = abs(cut) < 1
        c.segment((fx(0), fy(0)), (fx(28), fy(0)), width=0.8)
        c.segment((fx(0), fy(-12)), (fx(0), fy(160)), width=0.8)
        for t in (0, 10, 20):
            c.segment((fx(t), fy(0)), (fx(t), fy(0) - 0.1), width=0.8)
            if t:
                c.text((fx(t), fy(0) - 0.12), STRUT + str(t), pos="below", size="small", gap=0)
        for s in (0, 50, 100, 150):
            c.segment((fx(0), fy(s)), (fx(0) - 0.1, fy(s)), width=0.8)
            if k == 0:
                c.text((fx(0) - 0.14, fy(s)), STRUT + str(s), pos="left", size="small", gap=0)
        c.segment((fx(0), fy(cut)), (fx(26), fy(cut + 26 * slope)), color=TURN if good else GREY, width=1.3)
        measured(c, [(fx(first + 2 * n + 1.5), fy(y)) for n, y in enumerate(SHIFTS)], r=0.06)
        c.circle((fx(0), fy(cut)), 0.12, color=RIGHT if good else WRONG, width=1.4, fill=None)
        (hook if good else cross)(c, x0 + 0.45, 6.0, 0.18)
        c.text((x0 + 0.1, 7.2), STRUT + f"first $J = {first}$, {'odd' if first % 2 else 'even'}", pos="right", gap=0)
        words = f"{MINUS}{-cut:.0f}" if round(cut) < 0 else f"$+${cut:.0f}" if round(cut) else "0"
        c.text((fx(28), fy(20)), STRUT + f"cuts at {words}", pos="left", size="small", color=RIGHT if good else WRONG, gap=0)
        c.text((fx(14), 1.05), r"\strut $J + \frac{3}{2}$", pos="below", size="small", gap=0)
    c.text((0.35, 6.75), STRUT + "shift, cm$^{-1}$", pos="right", size="small", gap=0)
    says(c, 13.2, 0.25, "measured on the print")
