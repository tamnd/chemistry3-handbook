"""S14, Chapter 3, fig:brg-problem-three-films. The first red picture of one lamp behind the films A, B and C."""

import math

from _s14_03 import STRUT, dark, film, lamp, page

from chb.figlib import FULL, figure

STEPS = {"A": (2000, 33.2), "B": (1000, 81.1), "C": (3340, 19.2)}


@figure("s14-03-problem-three-films", size=(FULL, 2.35), kind="spectrum",
        alt="Three dark strips over one scale from 0 to 90 centimetres, with the lamp at 0. The first red picture of film A stands a little over 33 centimetres, that of B a little over 81, that of C a little over 19.")
def three_films(c):
    page(c, FULL, 2.35)
    x0, k = 1.6, 0.124
    for j, (name, (step, cm)) in enumerate(STEPS.items()):
        side = 100 * math.tan(math.radians(film(step)))
        assert abs(side - cm) < 0.06, (name, side)
        y = 5.2 - 1.25 * j
        dark(c, 1.15, y - 0.45, 13.2, y + 0.45)
        c.text((0.6, y), STRUT + name, size="large")
        lamp(c, x0, y, 0.15)
        lamp(c, x0 + k * side, y, 0.1)
    y = 1.55
    c.segment((x0, y), (x0 + k * 92, y), color="ink", width=1.0)
    for t in range(93):
        c.segment((x0 + k * t, y), (x0 + k * t, y + (0.3 if t % 10 == 0 else 0.2 if t % 5 == 0 else 0.12)), color="ink", width=0.8 if t % 10 == 0 else 0.45)
        if t % 10 == 0:
            c.label((x0 + k * t, y - 0.32), str(t), pos="center")
    c.text((7.2, 0.5), STRUT + "distance from the lamp on the wall, in cm")
