"""O3, Chapter 11, fig:ipr-opening-eight-clocks. Eight glasses from pure ethanol to pure water, and the half-life of tert-butyl chloride in each."""

from _o3_11 import (
    ORDER,
    OUT,
    POINT,
    POOR,
    STRUT,
    TIMES,
    cup,
    math,
    page,
    spread,
    tint,
    words,
)
from chb.figlib import FULL, figure


@figure("o3-11-opening-eight-clocks", size=(FULL, 2.3), kind="drawing",
        alt="Eight glasses in a row, with 100, 90, 80, 70, 60, 50, 40 and 0 percent of ethanol. More and more blue dots of water are in them. The clocks under them say 83 days, 4.6 days, 21 hours, 4.7 hours, 91 minutes, 31 minutes, 9.0 minutes and 21 seconds.")
def views(c):
    page(c, FULL, 2.3)
    words(c, 0.2, 5.5, "ethanol, percent by volume")
    for k, p in enumerate(ORDER):
        x = 1.0 + 1.637 * k
        c.text((x, 5.0), f"{p}")
        cup(c, x - 0.6, 2.35, 1.2, 2.3, 1.85, tint(POOR, 0.94 - 0.0022 * (100 - p)))
        spots = spread(20, (x - 0.45, 2.5, x + 0.45, 4.05), 0.2, seed=3 + k)
        for i, (a, b) in enumerate(spots):
            wet = i < round((100 - p) / 5)
            c.circle((a, b), 0.065, fill=POOR if wet else tint(OUT, 0.55), color=None)
        c.circle((x, 1.25), 0.68, fill="white", color=POINT, width=1.1)
        for q in range(12):
            u = math.radians(30 * q)
            c.segment((x + 0.6 * math.cos(u), 1.25 + 0.6 * math.sin(u)), (x + 0.68 * math.cos(u), 1.25 + 0.68 * math.sin(u)), color=POINT, width=0.6)
        number, unit = TIMES[k].split()
        c.text((x, 1.42), STRUT + rf"\textbf{{{number}}}")
        c.text((x, 1.02), STRUT + unit, size="footnotesize")
    c.text((6.73, 0.25), STRUT + "blue: water, brown: ethanol", color="mutedtext", size="footnotesize")
