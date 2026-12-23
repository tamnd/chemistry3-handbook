"""S14, Chapter 3, fig:brg-two-films. White light through 300 and 600 lines in each millimetre: computed places of the colours."""

import math

from _s14_03 import STRUT, colour, dark, film, page

from chb.figlib import FULL, figure

COLOURS = "real"
K = 11.6                       # cm of the picture for a wall as far away as the lamp


@figure("s14-03-two-films", size=(FULL, 2.2), kind="spectrum",
        alt="Two dark strips with a white lamp in the middle. With 300 lines there are two bands of colour on each side, violet inside and red outside, close to the lamp. With 600 lines there is one band on each side. It is wider and stands about twice as far out.")
def two_films(c):
    page(c, FULL, 2.2)
    for y, lines in ((3.15, 300), (0.45, 600)):
        dark(c, 0.2, y, 13.26, y + 1.6)
        mid = 6.73
        step = 1e6 / lines
        for n in (1, 2):
            for i in range(149):
                nm = 401 + 2 * i
                f0, f1 = film(step, n, nm - 1.6), film(step, n, nm + 1.6)
                if f1 is None or K * math.tan(math.radians(f1)) > 6.2:
                    continue
                u0, u1 = (K * math.tan(math.radians(f)) for f in (f0, f1))
                for s in (1, -1):
                    c.path([(mid + s * u0, y + 0.45), (mid + s * u1, y + 0.45), (mid + s * u1, y + 1.15), (mid + s * u0, y + 1.15)], closed=True, color=None, fill=colour(nm))
        c.path([(mid - 0.07, y + 0.35), (mid + 0.07, y + 0.35), (mid + 0.07, y + 1.25), (mid - 0.07, y + 1.25)], closed=True, color=None, fill="white")
        c.text((mid, y + 1.92), STRUT + f"{lines} lines in each millimetre")
