"""F3, Tables, fig:f3-shapes. The flat shape, the triangle and the bell, each with one standard uncertainty marked."""

import math

from _f3_05 import READ, SPREAD
from _f3_99 import FLAT, SHARES, TRIANGLE, check_page

from chb.figlib import FULL, figure, tint

check_page()
BELL_A = 0.42                                          # the standard deviation that is drawn, in the units of a


def flat(x):
    return 0.5 if abs(x) <= 1 else 0.0


def triangle(x):
    return max(0.0, 1 - abs(x))


def bell(x):
    return math.exp(-(x / BELL_A) ** 2 / 2) / BELL_A / math.sqrt(2 * math.pi)


SHAPES = (("flat, from $-a$ to $a$", flat, 1.0, FLAT, "flat", r"u = a/\sqrt{3}"), ("triangle, from $-a$ to $a$", triangle, 1.0, TRIANGLE, "triangle", r"u = a/\sqrt{6}"),
          ("bell, without an end", bell, 1.45, BELL_A, "bell", r"u = s"))


@figure("f3-99-shapes", size=(FULL, 1.9), panels=3, cols=3, kind="graph", aspect="auto",
        alt="Three shapes of the same area with the middle part shaded, from minus u to plus u. Flat between minus a and a: u is a over the root of 3, "
            "and 57.7 percent lie inside. Triangle: u is a over the root of 6, and 65.0 percent lie inside. Bell: u is the standard deviation, and 68.3 "
            "percent lie inside.")
def shapes(cs):
    for c, (name, f, end, u, key, words) in zip(cs, SHAPES, strict=True):
        c.caption = name
        c.view(-1.6, 1.6, -0.3, 1.32)
        grid = [-u + 2 * u * k / 60 for k in range(61)]
        c.polygon([(-u, 0), *[(x, f(x)) for x in grid], (u, 0)], color=None, fill=tint(SPREAD, 0.7))
        line = [-end + 2 * end * k / 120 for k in range(121)]
        c.path(([(-end, 0)] if key == "flat" else []) + [(x, f(x)) for x in line] + ([(end, 0)] if key == "flat" else []), color=READ, width=1.4)
        c.segment((-1.55, 0), (1.55, 0), width=0.7)
        for s, w in ((-1, "-u"), (1, "u")):
            c.segment((s * u, 0), (s * u, f(u)), color=SPREAD, width=1.0)
            c.label((s * u, -0.04), w, pos="below", color=SPREAD)
        c.text((0, 0.2), f"{SHARES[key]:.1f}" + r"\%", pos="center", size="small")
        c.label((0, 1.18), words, pos="center", color=SPREAD)
