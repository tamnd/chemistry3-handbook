"""T2, Chapter 5, fig:cnv-dye-thread. A thread of colour in a pipe of 15 mm at four speeds. The same rule draws the moving figure
interactive/cnv-dye-thread."""

from _t2 import GREY, SUGAR, WATER, words
from _t2_05 import BACK, NU, math, page, rect, tint

from chb.figlib import FULL, figure

STRANDS, LONG = 7, 40.0                                             # LONG: the length of the pipe in widths


def chance(j, k):
    """A number from 0 to 1 that looks like chance and is the same in the moving figure."""
    v = math.sin(12.9898 * (j + 1) + 78.233 * (k + 1)) * 43758.5453
    return v - math.floor(v)


def wild(re, s):
    """How wild the thread is at the distance s (in widths of the pipe): 0 for a straight line and 1 for a full pipe. A rule of ours."""
    if re < 2100:
        return 0.0
    if re < 4000:
        share = (re - 2100) / 1900
        puff = 0.5 + 0.5 * math.sin(2 * math.pi * (s / 15.0 - 0.35))
        return max(0.0, min(1.0, (puff - (1 - share)) / 0.25)) * min(1.0, max(0.0, (s - 5) / 4)) * (0.5 + 0.5 * share)
    start = 3 + 10 * math.sqrt(4000 / re)
    return max(0.0, min(1.0, (s - start) / 6))


def strand(re, j, n=1100):
    """Points (s, y) with y from -1 to 1 for one strand of the thread."""
    out = []
    for i in range(n + 1):
        s = LONG * i / n
        a = wild(re, s)
        x, y = 0.0, 0.0
        for k in range(4):
            turn = 2 * math.pi * (s * (0.21 + 0.19 * k + 0.10 * chance(j, k)) + chance(j, k + 7))
            y += math.sin(turn) * (0.42, 0.28, 0.2, 0.16)[k]
            x += math.cos(1.7 * turn) * (0.5, 0.42, 0.36, 0.3)[k]
        out.append((s + a * x, 0.92 * a * max(-1, min(1, y))))
    return [(s, y) for s, y in out if s <= LONG]


@figure("t2-05-dye-thread", size=(FULL, 3.1), kind="drawing",
        alt="Four pipes one below the other. In the first two a straight thread runs to the end. In the third the thread is broken into "
            "curls in some places. In the fourth it breaks up after a short way, and the colour fills the pipe.")
def views(c):
    page(c, FULL, 3.1)
    left, wide, r = 2.4, 8.3, 0.5
    words(c, 1.15, 7.45, "speed", colour="mutedtext")
    words(c, 12.1, 7.45, "Re", colour="mutedtext")
    for i, u in enumerate((0.05, 0.13, 0.20, 0.53)):
        re = u * 0.015 / NU
        y = 6.55 - 1.75 * i
        rect(c, left, y - r, left + wide, y + r, colour=None, fill=WATER, k=0.9, width=0, layer=BACK)
        for z in (y - r, y + r):
            c.segment((left, z), (left + wide, z), color=GREY, width=1.8)
        put = lambda p: (left + wide * p[0] / LONG, y + 0.93 * r * p[1])                          # noqa: E731,B023
        for j in range(STRANDS if re > 2100 else 1):
            c.path([put(p) for p in strand(re, j)], color=SUGAR if j == 0 else tint(SUGAR, 0.35), width=1.3 if j == 0 else 0.6)
        words(c, 1.15, y, f"{u:.2f} m/s")
        words(c, 12.1, y, f"{round(re, -2):.0f}")
