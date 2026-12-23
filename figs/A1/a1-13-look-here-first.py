"""A1, Chapter 13, fig:ubg-look-here. The four doubts once as lengths and once as squares."""

from _a1_13 import SOURCES, STRUT, W, bar, page, square
from chb.figlib import FULL, figure

H, K = 2.05, 3.9                       # K centimetres for one percent, in both parts


@figure("a1-13-look-here-first", size=(FULL, H), aspect="auto", kind="drawing",
        alt="On the left four bars: iodine 0.30, end point 0.60, glass 0.10, repeats 0.40. On the right the same four as squares with the same sides. The end point is by far the largest square, and the glass is a speck.")
def look(c):
    page(c, FULL, H)
    for k, (name, u, colour) in enumerate(SOURCES):
        bar(c, 1.95, 3.55 - 0.8 * k, K * u, colour, 0.44, f"{u:.2f}", name)
    c.text((2.9, 4.75), STRUT + "as lengths", color="mutedtext")
    c.text((9.9, 4.75), STRUT + "as squares", color="mutedtext")
    x = 6.65
    for name, u, colour in SOURCES:
        square(c, x, 0.95, K * u, colour, "" if u < 0.2 else f"{u:.2f}", name)
        x += K * u + 0.38
    assert x - 0.38 < W
    c.segment((5.85, 0.4), (5.85, 4.9), color="light", width=0.8)
