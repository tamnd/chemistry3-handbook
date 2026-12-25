"""F7, Chapter 14, fig:flx-fan. One fan with three blades and three times of the shutter. The shade is the part of the time in which a blade covers the place."""

import math

from _f7_14 import DARK, page, polar, square

from chb.figlib import FULL, figure

BLADE, TURNS = 40, 20                                                              # degrees, turns in a second
TIMES = ((1 / 1000, r"\tfrac{1}{1000}"), (1 / 120, r"\tfrac{1}{120}"), (1 / 60, r"\tfrac{1}{60}"))


def covered(angle, seconds, n=400):
    """The part of the time in which one of the three blades lies over this angle."""
    way = 360 * TURNS * seconds
    return sum(((angle - way * (k + 0.5) / n) % 120) < BLADE for k in range(n)) / n


@figure("f7-14-shutter-and-fan", size=(FULL, 2.5), kind="drawing",
        alt="Three still pictures of one fan in front of a wall. With a shutter of a thousandth of a second it has three clear blades. With a hundred-and-twentieth of a second there are three wide shades with soft edges. With a sixtieth of a second it is an even grey disc.")
def fan(c):
    page(c, FULL, 2.5)
    for k, (seconds, tex) in enumerate(TIMES):
        m = (2.3 + 4.43 * k, 3.75)
        for j in range(8):                                                          # the wall behind
            y = m[1] - 2.05 + 0.58 * j
            c.segment((m[0] - 2.1, y), (m[0] + 2.1, y), color="light", width=0.8)
            for i in range(4):
                x = m[0] - 1.75 + 1.1 * i + 0.55 * (j % 2)
                if j < 7 and abs(x - m[0]) < 2.1:
                    c.segment((x, y), (x, y + 0.58), color="light", width=0.8)
        shade, step = [round(covered(a + 1, seconds), 3) for a in range(0, 360, 2)], 2
        a = 0
        while a < 180:                                                              # pieces of one shade are one piece
            b = a
            while b < 180 and shade[b] == shade[a]:
                b += 1
            if shade[a]:
                arc = [polar(1.75, 90 + step * q, m) for q in range(a, b + 1)]
                inner = [polar(0.3, 90 + step * q, m) for q in range(b, a - 1, -1)]
                c.path(arc + inner, closed=True, color=None, fill=DARK, opacity=0.8 * shade[a])
            a = b
        c.circle(m, 1.95, color=DARK, width=2.2)
        c.circle(m, 0.3, color=DARK, fill=DARK)
        c.label((m[0], 0.95), rf"{tex}\ \text{{second}}", pos="center")
        c.text((m[0], 0.35), f"{360 * TURNS * seconds:.0f} degrees", size="small", color="mutedtext")
    assert min(covered(a, 1 / 60) for a in range(120)) > 0.33 > 0.0 == covered(100, 1 / 1000)
    assert abs(math.fsum(shade) / len(shade) - 1 / 3) < 0.01
