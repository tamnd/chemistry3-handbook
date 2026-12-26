"""A3, Chapter 10: race of ions."""

from _a3_10 import ANALYTE, INK, LIGHT, METAL, RIGHT, ion, page, words
from _a3_10_model import flight
from chb.figlib import FULL, figure


@figure("a3-10-race-of-ions", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="Five tracks of one metre, at 0, 1.4, 2.8, 4.2 and 5.6 microseconds. The ion with 69 is always ahead and is at the end "
            "at 4.2 microseconds. The ion with 138 is at 94 centimetres at the last moment, and the ion with 195 at 79 centimetres.")
def race_of_ions(c):
    page(c, FULL, 2.9)
    x0, w = 2.0, 10.9
    for k in range(5):
        y, t = 6.35 - 1.05 * k, 1.4 * k
        c.segment((x0, y - 0.32), (x0 + w, y - 0.32), color=METAL, width=1.0)
        words(c, 0.15, y - 0.1, f"{t:.1f} µs", pos="right")
        for m, r, ink in ((195.0877, 0.23, ANALYTE), (138.0662, 0.19, RIGHT), (69.0447, 0.15, LIGHT)):
            s = min(1, t / (flight(m) * 1e6))
            ion(c, x0 + w * s, y + (0 if k else {195.0877: 0.0, 138.0662: 0.42, 69.0447: 0.78}[m]), r, ink)
    for s in range(0, 11, 2):
        x = x0 + w * s / 10
        c.segment((x, 1.75), (x, 1.62), color=INK, width=0.8)
        words(c, x, 1.4, str(s / 10) if s % 10 else str(s // 10))
    words(c, x0 + w / 2, 0.95, "way, m")
    for x, t, ink in ((3.4, "69.04", LIGHT), (6.6, "138.07", RIGHT), (9.9, "195.09", ANALYTE)):
        ion(c, x, 0.35, 0.16, ink)
        words(c, x + 0.3, 0.35, t, ink, "right")
