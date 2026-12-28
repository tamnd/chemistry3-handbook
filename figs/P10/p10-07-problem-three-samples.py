"""P10, Chapter 7, a problem. The net rates of three samples, and a piece of the curve."""

import math

from _p10_07 import CARBON, GREY, draw_curve, page, plot, ranges, rect, says, words

from chb.figlib import FULL, figure, tint

H = 3.2
STANDARD, RATES = 60.0, (("D", 46.8), ("E", 48.6), ("G", 51.2))
AGES = [round(-8033 * math.log(r / STANDARD)) for _, r in RATES]


@figure("p10-07-problem-three-samples", size=(FULL, H), kind="graph",
        alt="Left, four bars of net rates in counts per minute: the standard 60.0 and three samples with 46.8, 48.6 and 51.2. Right, the curve IntCal20 from 100 BC to AD 900. It falls from about 2,080 to 1,130 with waves near AD 300 and a steep step near AD 600 and AD 770.")
def draw(c):
    page(c, FULL, H)
    left = plot(c, (1.1, 1.3, 4.7, 6.5), (0, 4), (0, 65), (), (0, 20, 40, 60), "", "counts per minute", grid=True)
    for k, (n, r) in enumerate((("standard", STANDARD), *RATES)):
        (x0, y0), (x1, y1) = left(k + 0.15, 0), left(k + 0.85, r)
        rect(c, x0, y0, x1, y1, colour=GREY if k == 0 else CARBON, fill=tint(GREY if k == 0 else CARBON, 0.65))
        words(c, (x0 + x1) / 2, y1 + 0.25, f"{r:.1f}")
        words(c, (x0 + x1) / 2, 0.95, n if k else "std.")
    at = plot(c, (6.4, 1.3, 13.0, 6.5), (-100, 900), (1100, 2150), (1, 200, 400, 600, 800), (1200, 1400, 1600, 1800, 2000), "year AD", "radiocarbon age BP", grid=True, ytick=lambda v: f"{v:,}")
    draw_curve(c, at, -100, 900, step=4)
    says(c, 0.1, 0.2, "invented rates, real curve", pos="right")


HELD = [ranges(a, 25, -800, 1500) for a in AGES]
