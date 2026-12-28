"""Slices of silicon in one scale, from 25 mm in 1960 to 300 mm in 1999."""

from _m2_making import *

SLICES = ((25, 1960), (51, 1969), (76, 1972), (100, 1976), (125, 1981), (150, 1983), (200, 1992), (300, 1999))
SCALE = 0.0112                                         # cm on paper for one millimetre


@figure("m2-12-pulled-from-the-melt", size=(FULL, 2.05), aspect="auto", kind="drawing",
        alt="Eight round slices of silicon in one scale, side by side: 25 millimetres in 1960, 51 in 1969, 76 in 1972, 100 in 1976, 125 in 1981, 150 in 1983, 200 in 1992 and 300 in 1999.")
def slices(c):
    page(c, FULL, 2.05)
    x = 0.05
    for mm, year in SLICES:
        w = max(mm * SCALE, 0.88)
        r = mm * SCALE / 2
        c.circle((x + w / 2, 1.3 + r), r, fill=tint(GREY, 0.65), color=EDGE, width=1.0)
        words(c, x + w / 2, 0.92, str(year))
        words(c, x + w / 2, 0.45, str(mm), colour="mutedtext")
        x += w + 0.1
    words(c, 0.1, 4.75, "width in mm, below the year", "right", "mutedtext")
