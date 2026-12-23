"""A2, Chapter 8, fig:cpl-ethyl-measured. The two combs of the ethyl group of 4-ethylphenol with their gaps in hertz."""

from _a2_08 import AXIS, FULL, GREY, STRUT, bars, figure, measured, page, places, row, sheet, span

PARTS = ((5.15, 2.442, 2.356, (2.44, 2.42, 2.40, 2.38, 2.36), 3), (1.05, 1.105, 1.031, (1.10, 1.08, 1.06, 1.04), 2))


@figure("a2-08-ethyl-measured", size=(FULL, 3.55), aspect="auto", kind="spectrum",
        alt="Two measured combs, one under the other. Above, four lines near 2.40 ppm with three gaps between 7 and 8 Hz, and beside them bars with 1, 3, 3, 1. "
            "Below, three lines near 1.07 ppm with two gaps between 7 and 8 Hz, and beside them bars with 1, 2, 1.")
def ethyl(c):
    page(c, FULL, 3.55)
    for y0, left, right, ticks, n in PARTS:
        s = sheet(c, (0.4, 0.4 + 88 * (left - right), y0, y0 + 2.6), left, right, ticks, axis=AXIS if n == 2 else "", gap=0.88)
        measured(c, s, 681)
        ls = places(681, left, right)
        for a, b in zip(ls, ls[1:], strict=False):
            c.segment((s.x(a), y0 + 2.45), (s.x(a), y0 + 2.9), color=GREY, width=0.5)
            c.segment((s.x(b), y0 + 2.45), (s.x(b), y0 + 2.9), color=GREY, width=0.5)
            span(c, s.x(a), s.x(b), y0 + 2.75, f"{(a - b) * 500:.1f}", gap=1)
        c.text((s.x(ls[-1]) + 0.35, y0 + 2.9), STRUT + "Hz", pos="right", gap=0)
        x0 = 10.75 - 0.5 * n
        c.segment((8.8, y0), (12.7, y0), color=GREY, width=0.6)
        bars(c, x0, 1.0, y0, row(n), 2.34, GREY, 3.0)
        for k, v in enumerate(row(n)):
            c.text((x0 + k, y0 - 0.27), STRUT + str(v))
        c.text((10.75, y0 + 2.75), STRUT + f"{n} neighbours", color=GREY)
