"""F2, Chapter 1, fig:rsk-hundred-times. 100 mg and 10 g of a powder of 1 g/cm3 as heaps beside a coin of 23 mm, in one scale."""

import math

from _f2_01 import STEEL, tint, words

from chb.figlib import FULL, figure

STEEP = 0.62                                            # height of a heap in parts of its radius


def radius(volume):                                     # cm3 to cm: V = pi r^2 (STEEP r) / 3
    return (3 * volume / (math.pi * STEEP)) ** (1 / 3)


SMALL, LARGE = radius(0.1), radius(10)
assert abs(LARGE / SMALL - 100 ** (1 / 3)) < 1e-9 and round(LARGE, 2) == 2.49 and round(SMALL, 2) == 0.54


@figure("f2-01-hundred-times", size=(FULL, 1.25), kind="drawing",
        alt="Three things in one scale: a small heap of white powder, about one centimetre wide, 100 mg; a coin of 23 mm that stands on its edge; and a heap about five centimetres wide, 10 g.")
def hundred_times(c):
    c.view(0, 13.4, -0.75, 2.4)
    c.segment((0.3, 0), (13.1, 0), width=0.9)
    for x, r, name in ((2.2, SMALL, "100 mg"), (9.6, LARGE, "about 10 g")):
        h = STEEP * r
        c.path([(x + r * (i / 20 - 1), h * (1 - abs(i / 20 - 1)) ** 0.92 * (1 if abs(i / 20 - 1) > 0.08 else 0.985)) for i in range(41)], closed=True, fill=tint(STEEL, 0.82), color="ink", width=0.9)
        words(c, x, -0.42, name, size="small")
    c.circle((5.1, 1.16), 1.16, fill=tint("#C08A1E", 0.45), color="#8A6A2F", width=1.1)
    c.circle((5.1, 1.16), 0.98, color="#8A6A2F", width=0.6)
    words(c, 5.1, -0.42, "a coin of 23 mm", size="small")
