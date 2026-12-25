"""P6, Chapter 13, fig:nei-check-row. The mean mark of sixteen squares in three cases, for the reader to name."""

from _p6_13 import FACTOR, FULL, MANY, WAY, count_sixteen, exp, graph, page, words
from chb.figlib import figure


def ring_of_sixteen():
    """How many ways of a ring of 16 have each pair of breaks and mark without sign."""
    lot = {}
    for v in range(65536):
        key = ((v ^ (v >> 1 | (v & 1) << 15)).bit_count(), abs(2 * v.bit_count() - 16))
        lot[key] = lot.get(key, 0) + 1
    return lot


@figure("p6-13-check-row-or-sheet", size=(0.9 * FULL, 2.4), kind="graph",
        alt="Temperature from 0.5 to 4, mean mark from 0 to 1. Curve A stays near 1 up to 1.5 and falls to about 0.4. Curve B falls "
            "earlier and lies lower. Curve C is a flat line at 0.2.")
def f(c):
    page(c, 0.9 * FULL, 2.4)
    g = graph(c, (1.4, 1.25, 10.9, 5.2), (0.5, 4), (0, 1.05), [1, 2, 3, 4], [0, 0.5, 1.0], r"$kT/\varepsilon_\mathrm{n}$", "mean mark of 16 squares")
    lot = ring_of_sixteen()
    def chain(t):
        w = {k: n * exp(-2 * k[0] / t) for k, n in lot.items()}
        return sum(k[1] * v for k, v in w.items()) / (16 * sum(w.values()))
    free = sum(k[1] * n for k, n in lot.items()) / (16 * 65536)
    ts = [0.5 + 0.05 * i for i in range(71)]
    c.path([g(t, count_sixteen(t)) for t in ts], color=MANY, width=1.5)
    c.path([g(t, chain(t)) for t in ts], color=WAY, width=1.5, dash="dashed")
    c.path([g(0.5, free), g(4, free)], color=FACTOR, width=1.5)
    for name, v, up, color in (("A", count_sixteen(4), 0, MANY), ("B", chain(4), 0.1, WAY), ("C", free, -0.1, FACTOR)):
        words(c, g(4.05, 0)[0], g(4, v)[1] + up, name, pos="right", color=color)
    assert f"{free:.2f}" == "0.20"
