"""E3, Chapter 7, fig:oil-light-metal. A portion of blue light against the weak bond, and an iron atom that lowers the hill."""

import math

from _e3_07 import FULL, GUARD, INK, RAD, atom, figure, graph, lines, math, page, tint, words


@figure("e3-07-light-and-metal", size=(FULL, 2.9), aspect="auto", kind="energy-profile",
        alt="Left, two bars: the weak O-O bond with 197 kJ per mole and blue light of 450 nm with 266 kJ per mole. Right, two hills "
            "over the same way: a high one without metal and a low one with iron, both from a hydroperoxide to radicals. The hills "
            "are drawn as an idea.")
def light_metal(c):
    page(c, FULL, 2.9)
    f = graph(c, (0, 2), (0, 300), (1.2, 1.35, 5.4, 5.9), [], [0, 100, 200, 300], "", "kJ/mol")
    for x, v, color, rows in ((0.5, 197, RAD, ("the weak", "bond")), (1.5, 266, "#1D4ED8", ("blue light,", "450 nm"))):
        p, q = f.P((x - 0.27, 0)), f.P((x + 0.27, v))
        c.polygon([p, (q[0], p[1]), q, (p[0], q[1])], fill=tint(color, 0.55), color=color, width=1.0)
        words(c, f.P((x, 0))[0], q[1] + 0.28, str(v), color=color)
        lines(c, f.P((x, 0))[0], 0.75, rows)
    x0, x1, y0 = 7.4, 12.9, 2.1
    c.arrow((x0 - 0.3, 1.35), (x0 - 0.3, 6.05), color=INK)
    c.arrow((x0 - 0.3, 1.35), (x1 + 0.2, 1.35), color=INK)
    words(c, x0 - 0.4, 6.35, "energy", pos="above right")

    def hill(t, top, end):
        return y0 + end * (3 * t * t - 2 * t ** 3) + top * math.exp(-((t - 0.5) / 0.15) ** 2)
    for top, end, color in ((2.6, 1.5, RAD), (0.75, 0.25, GUARD)):
        c.path([(x0 + (x1 - x0) * k / 100, hill(k / 100, top, end)) for k in range(101)], color=color, width=2.0)
    words(c, 11.35, 5.4, "heat only", color=RAD, pos="right")
    words(c, 11.9, 2.92, "with iron", color=GUARD)
    atom(c, 7.95, 1.75, "ROOH")
    words(c, 12.25, 1.75, "radicals")
    words(c, 10.0, 0.75, "drawn as an idea", color="mutedtext")
