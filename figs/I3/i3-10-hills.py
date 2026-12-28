"""I3, Chapter 10: hills and valleys. fig:hyg-wall, fig:hyg-rare, fig:hyg-check-hand. The heights with a number are those of the examples; the shapes are sketches."""

import math

from _i3 import GIFT, METAL, OTHER, PHOSPHINE, SHORE, ce, page, panel, say, span
from chb.figlib import FULL, figure

RT = 8.314462618e-3 * 298.15


def path(points, n=24):
    """A smooth line through valleys and passes, flat at each of them."""
    out = []
    for (x0, y0), (x1, y1) in zip(points, points[1:], strict=False):
        out += [(x0 + (x1 - x0) * k / n, y0 + (y1 - y0) * (1 - math.cos(math.pi * k / n)) / 2) for k in range(n)]
    return [*out, points[-1]]


@figure("i3-10-wall-without-a-metal", size=(FULL, 2.75), aspect="auto", kind="energy-profile",
        alt="Two energy profiles from the alkene and hydrogen down to the alkane, 136 kJ per mol lower. Without a metal there is one hill of at least 133 kJ per mol. With the metal there are "
            "several low hills, and the highest pass lies 77 above the start.")
def wall(c):
    page(c, FULL, 2.75)
    s = 0.0182
    Y = lambda e: 3.35 + s * e
    for x, title in ((0.1, "without a metal"), (6.88, "with the metal")):
        panel(c, x, 0.1, x + 6.48, 6.88, title)
    one = [(0.5, 0), (1.5, 0), (3.2, 133), (4.9, -136), (6.1, -136)]
    c.path([(0.1 + x, Y(e)) for x, e in path(one)], color=OTHER, width=2.2)
    two = [(0.4, 0), (0.9, 0), (1.45, 55), (1.9, 36), (2.3, 52), (2.75, 18), (3.35, 77), (3.95, -20), (4.3, 5), (5.1, -136), (6.1, -136)]
    c.path([(6.88 + x, Y(e)) for x, e in path(two)], color=GIFT, width=2.2)
    for x0, top, words, hue, at in ((0.1, 133, r"at least 133", OTHER, 3.2), (6.88, 77, "77", GIFT, 3.35)):
        c.segment((x0 + 0.5, Y(0)), (x0 + 5.9, Y(0)), color=SHORE, width=0.8, dash="dashed")
        c.arrow((x0 + at, Y(0)), (x0 + at, Y(top) - 0.05), color=hue, width=1.3)
        say(c, x0 + at - (0.6 if top > 100 else 0.6), Y(0) - (0.85 if top > 100 else 0.35), words + r" kJ/mol", color=hue)
        say(c, x0 + 5.35, Y(-136) - 0.35, "alkane")
        c.arrow((x0 + 5.75, Y(0)), (x0 + 5.75, Y(-136) + 0.05), color="mutedtext", width=1.0)
        say(c, x0 + 5.65, Y(-50), "$-136$", pos="left", color="mutedtext")
    say(c, 0.4, Y(0) - 0.35, "alkene, " + ce("H2"), pos="right")
    say(c, 7.1, Y(0) - 0.35, "start", pos="right")


def two_ways(c, low, high, names):
    """Two valleys in the middle with a low hill between them, and a pass on each side. low and high are the heights left and right."""
    s = 0.066
    Y = lambda e: 1.35 + s * e
    pts = [(0.4, high[0] - 30), (2.6, high[0]), (5.1, low[0]), (6.7, 28), (8.3, low[1]), (10.8, high[1]), (13.0, high[1] - 30)]
    c.path([(x, Y(e)) for x, e in path(pts)], color=METAL, width=2.4)
    for x, e, name, hue in ((5.1, low[0], names[0], PHOSPHINE), (8.3, low[1], names[1], GIFT)):
        c.circle((x, Y(e) + 0.13), 0.13, fill=hue, color=hue, width=1.0)
        say(c, x, Y(e) - 0.35, name, color=hue)
    return Y


@figure("i3-10-rare-one-wins", size=(FULL, 2.65), aspect="auto", kind="energy-profile",
        alt="Two valleys in the middle with a low hill between them. The left valley is 5.7 kJ per mol deeper. The pass on the right is 11.4 kJ per mol lower than the pass on the left.")
def rare(c):
    page(c, FULL, 2.65)
    own = 60
    gap, less = RT * math.log(10), RT * math.log(990)
    assert abs(gap - 5.7) < 0.05 and abs(less - 17.1) < 0.05 and abs(less - gap - RT * math.log(99)) < 1e-9
    Y = two_ways(c, (0, gap), (own, own - less + gap), ("the common one", "the rare one"))
    c.segment((2.6, Y(own)), (10.8, Y(own)), color=SHORE, width=0.9, dash="dashed")
    span(c, 10.8, Y(own - less + gap) + 0.08, Y(own), "11.4 lower", hue=OTHER)
    c.segment((5.4, Y(0)), (7.1, Y(0)), color=SHORE, width=0.9, dash="dashed")
    c.segment((7.4, Y(gap)), (8.1, Y(gap)), color=SHORE, width=0.9, dash="dashed")
    say(c, 8.3, Y(gap) - 0.8, "5.7 higher", color=OTHER)
    say(c, 1.3, Y(own) + 0.4, "little product", color="mutedtext")
    say(c, 12.2, Y(own) + 0.4, "most product", color="mutedtext")
    say(c, 6.7, Y(28) + 0.35, "fast to and fro", color="mutedtext")


@figure("i3-10-check-which-hand", size=(FULL, 2.6), aspect="auto", kind="energy-profile",
        alt="Two valleys with a low hill between them. X on the left lies at 0 and its pass at 50. Y on the right lies at 5 and its pass at 47. Beyond the pass of X stands R, beyond that of Y "
            "stands S.")
def check_hand(c):
    page(c, FULL, 2.6)
    Y = two_ways(c, (0, 5), (50, 47), ("X, at 0", "Y, at 5"))
    say(c, 2.6, Y(50) + 0.38, "50")
    say(c, 10.8, Y(47) + 0.38, "47")
    say(c, 0.75, Y(8), r"\emph{R}", size="Large", color=PHOSPHINE)
    say(c, 12.7, Y(5), r"\emph{S}", size="Large", color=GIFT)
    say(c, 6.7, Y(66), "heights in kJ/mol", color="mutedtext")
