"""P8, Chapter 11, fig:dlv-ions-that-stick. A plus grain and a minus ion that sticks to it, and the measured zeta potential"""

import math

from _p8_11 import BLUE, GRAIN, ORANGE, RED, Paper, arrow, dot, grains, ion, page, rows, sign, tint, words

from chb.figlib import figure


@figure("p8-11-ions-that-stick", size=(5.3, 3.55), kind="graph", aspect="auto",
     alt="Above, three pairs of grains. At the left plus grains with a few minus ions on them push each other away. In the middle the charge is gone and the grains touch. At the right many minus ions sit on the grains, and they push each other away again. Below, measured points of the zeta potential against the concentration of the sticking ion. They fall from plus 80 millivolts through zero near 0.03 millimoles per litre to minus 77 millivolts and come back towards zero in much of it.")
def ions_that_stick(c):
    page(c, 5.3, 3.55)
    for k, (x, n, gap, t) in enumerate(((2.45, 2, 0.8, "a little: some plus is left"), (6.85, 8, 0.0, "more: no charge is left"), (11.0, 14, 0.8, "still more: now it is minus"))):
        r = 0.62
        for s in (-1, 1):
            u = x + s * (r + gap / 2)
            c.circle((u, 7.85), r, fill=tint(GRAIN, 0.6), color=GRAIN, width=1.0)
            for j in range(8):
                a = 2 * math.pi * (j + 0.5) / 8
                sign(c, u + 0.45 * math.cos(a), 7.85 + 0.45 * math.sin(a), 1, 0.11)
            for j in range(n):
                a = 2 * math.pi * (j + 0.5) / n + (0.4 if n == 2 else 0)
                if k == 1:
                    a = math.radians(45 + 270 * j / 7) + (math.pi if s > 0 else 0)
                ion(c, u + (r + 0.12) * math.cos(a), 7.85 + (r + 0.12) * math.sin(a), -1, 0.11)
            if gap:
                arrow(c, (u + s * 0.9, 7.85), (u + s * 1.28, 7.85), ORANGE, 2.0)
        words(c, x, 6.75, t, size="small")
    p = Paper(c, (1.6, 13.0), (1.2, 5.75), (6e-7, 1.6), (-90, 100), True)
    p.bottom([1e-6, 1e-5, 1e-4, 1e-3, 1e-2, 0.1, 1], "sticking ion in mmol/L (steps of ten)", ["0.001", "0.01", "0.1", "1", "10", "100", "1000"], grid=True)
    p.left([-80, -40, 0, 40, 80], "", grid=True)
    words(c, 1.85, 5.95, "zeta potential in mV", pos="right", size="small")
    c.segment(p.at(6e-7, 0), p.at(1.6, 0), width=0.9)
    for q in rows("P8/latex-forces/extract/sticking-ion.csv"):
        if q["quantity"] == "electrokinetic potential":
            dot(c, p.at(float(q["concentration"]), 1000 * float(q["value"])), "dot", "ink", 0.09)
    words(c, 5.3, 4.6, "plus grains", colour=RED, size="small")
    words(c, 3.7, 2.3, "minus grains", colour=BLUE, size="small")
