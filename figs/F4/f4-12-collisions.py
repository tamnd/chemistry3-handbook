"""F4, Chapter 12, fig:smi-collisions. The number of pairs with the same first part of the key, against the size of the collection."""

from math import log10, sqrt

from _f4_12 import COUNT, MARK, page

from chb.figlib import FULL, figure

ROOM = 2**65                                               # different first parts, 65 bits [inchifaq2026]
PUBCHEM = 1.19e8                                           # compounds in PubChem [kim2025]


def pairs(n):
    return n * n / 2 / ROOM


ONE = sqrt(2 * ROOM)
assert abs(pairs(PUBCHEM) / 1.9e-4 - 1) < 0.02 and abs(ONE / 8.6e9 - 1) < 0.01


@figure("f4-12-collisions", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="A graph with steps of ten on both axes. The number of expected pairs grows as the square of the number of molecules: a straight line that goes up two steps "
            "for each step to the right. PubChem with 119 million compounds is at 0.00019 pairs. One pair is expected at 8.6 thousand million compounds.")
def collisions(c):
    page(c, FULL, 3.0)
    x0, y0, dx, dy = 2.1, 1.35, 2.0, 0.55
    at = lambda n, p: (x0 + dx * (log10(n) - 6), y0 + dy * (log10(p) + 8))  # noqa: E731
    for k in range(6, 12):
        c.segment(at(10**k, 1e-8), at(10**k, 1e2), color="light", width=0.6)
        c.label((at(10**k, 1e-8)[0], y0 - 0.32), rf"10^{{{k}}}", pos="center", tick=True)
    for k in range(-8, 3, 2):
        c.segment(at(1e6, 10**k), at(1e11, 10**k), color="light", width=0.6)
        c.label((x0 - 0.5, at(1e6, 10**k)[1]), "1" if k == 0 else rf"10^{{{k}}}", pos="center", tick=True)
    c.arrow(at(1e6, 1e-8), (x0 + 5 * dx + 0.35, y0), color="ink", width=1.0)
    c.arrow(at(1e6, 1e-8), (x0, y0 + 10 * dy + 0.35), color="ink", width=1.0)
    c.text((x0 + 2.5 * dx, 0.42), r"\strut molecules in the collection")
    c.label((x0 + 0.15, y0 + 10 * dy + 0.3), r"\strut pairs with the same first part", pos="right", math=False, gap=0)
    c.segment(at(1e6, 1), at(1e11, 1), color=COUNT, width=1.2, dash="dashed")
    c.segment(at(1e6, pairs(1e6)), at(8.0e10, pairs(8.0e10)), color=MARK, width=2.0)
    p, q = at(PUBCHEM, pairs(PUBCHEM)), at(ONE, 1)
    c.segment(p, (p[0], y0), color=MARK, width=1.0, dash="dashed")
    c.circle(p, 0.12, fill=MARK, color=MARK, width=1.0)
    c.label((p[0] + 0.3, p[1] - 0.22), r"\strut PubChem: 119 million,", pos="right", math=False, gap=0, color=MARK)
    c.label((p[0] + 0.3, p[1] - 0.68), r"\strut 0.00019 pairs", pos="right", math=False, gap=0, color=MARK)
    c.circle(q, 0.12, fill="white", color=COUNT, width=1.6)
    c.label((x0 + 0.3, q[1] + 0.32), r"\strut one pair expected at 8.6 thousand million", pos="right", math=False, gap=0, color=COUNT)
