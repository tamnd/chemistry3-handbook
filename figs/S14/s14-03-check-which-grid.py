"""S14, Chapter 3, fig:brg-check-which-grid. The red spots of one lamp through three films, A, B and C."""

import math

from _s14_03 import STRUT, dark, film, lamp, page

from chb.figlib import FULL, figure

LINES = {"A": 500, "B": 300, "C": 1000}
K = 6.4                                            # cm of the picture for a wall as far away as the lamp


@figure("s14-03-check-which-grid", size=(FULL, 2.0), kind="spectrum",
        alt="Three dark strips, A, B and C, with a red lamp in the middle of each. In A the next spots stand about 2 centimetres to each side, in B a little more than 1 centimetre, and in C more than 5 centimetres.")
def which_grid(c):
    page(c, FULL, 2.0)
    for k, (name, lines) in enumerate(LINES.items()):
        y = 4.2 - 1.6 * k
        dark(c, 0.95, y - 0.6, 13.3, y + 0.6)
        c.text((0.5, y), STRUT + name, size="large")
        for n in (0, 1, 2, 3):
            a = film(1e6 / lines, n)
            if a is None or K * math.tan(math.radians(a)) > 5.9:
                continue
            for s in (1, -1) if n else (1,):
                lamp(c, 7.12 + s * K * math.tan(math.radians(a)), y, 0.17 if n == 0 else 0.13 - 0.02 * (n - 1))
