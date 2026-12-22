"""F2, Chapter 11, fig:air-fill-and-empty. The share f to the power n, on a log scale, for three pumps."""

import math

from _f2_11 import GOOD, HOT, NITROGEN

from chb.figlib import WIDE, figure

SHARES = [(0.2, HOT, r"20\,\% left each time"), (0.05, GOOD, r"5\,\% left"), (0.01, NITROGEN, r"1\,\% left")]
MARKS = [(0, "all of it"), (-2, "1 in 100"), (-4, "1 in 10\\,000"), (-6, "1 in a million"), (-8, "1 in 100 million")]
assert math.isclose(0.01 ** 3, 1e-6)
assert 0.2 ** 9 < 1e-6 < 0.2 ** 8


def at(n, e):
    return 3.3 + 0.86 * n, 5.75 + 0.6 * e


@figure("f2-11-fill-and-empty", size=(WIDE, 2.6), kind="graph",
        alt="A graph with the number of steps from 0 to 6 across and the share of the first oxygen upwards, each grid line a hundred times less. Three straight lines go down from the same point: "
            "with 20 percent left each time to less than 1 in 10 000 after six steps, with 5 percent left to 1 in 64 million after six, with 1 percent left to one in a million after three steps.")
def fill(c):
    c.view(0, 10.7, 0, 6.55)
    for e, words in MARKS:
        c.segment(at(0, e), at(6, e), color="light", width=0.7)
        c.text((at(0, e)[0] - 0.15, at(0, e)[1]), words, pos="left", gap=0)
    for n in range(7):
        c.segment((at(n, 0)[0], at(0, -8)[1]), (at(n, 0)[0], at(0, -8)[1] - 0.12), width=0.8)
        c.text((at(n, 0)[0], at(0, -8)[1] - 0.38), str(n), gap=0)
    c.segment(at(0, -8), at(6.4, -8), width=1.0, arrow="->")
    c.segment(at(0, -8), at(0, 0.35), width=1.0)
    c.text((at(3, 0)[0], 0.18), "steps", gap=0)
    for f, colour, words in SHARES:
        k = math.log10(f)
        pts = [at(n, n * k) for n in range(7) if n * k >= -8.001]
        c.path(pts, color=colour, width=1.5)
        for p in pts:
            c.circle(p, 0.1, fill=colour, color="white", width=0.6)
        n = {0.2: 4.45, 0.05: 3.55, 0.01: 3.25}[f]
        c.text((at(n, n * k)[0] + 0.2, at(n, n * k)[1] + 0.12), words, pos="right", gap=0, color=colour)
