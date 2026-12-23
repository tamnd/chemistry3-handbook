"""O1, Chapter 2, fig:drw-head-and-tail. How much of an alcohol goes into a litre of water: one OH against a growing tail."""

import itertools
import math

from _o1_02 import FAMILY, STRUT, Graph, page, zigzag
from chb.figlib import FULL, figure

H = 2.9
# g/L at 25 °C, PubChem 2026
GO = (("butan-1-ol", 63.2), ("pentan-1-ol", 22.0), ("hexan-1-ol", 5.9), ("heptan-1-ol", 1.67), ("octan-1-ol", 0.54))


@figure("o1-02-head-and-tail", size=(FULL, H), aspect="auto", kind="graph",
        alt="Five zigzag chains of 4 to 8 carbon atoms with one OH each, and bars on a scale of powers of ten for the grams that go into a litre "
            "of water: 63, 22, 5.9, 1.7 and 0.54. Each bar is shorter than the one before by about the same piece.")
def head_and_tail(c):
    page(c, FULL, H)
    g = Graph(c, 7.2, 1.05, 5.4, 5.8, (-1, 2), (0, 5)).ticks((-1, 0, 1, 2), (), "grams in one litre of water at 25 °C", names=("0.1", "1", "10", "100"))
    for k, (name, s) in enumerate(GO):
        y = g.at(0, 4.5 - k)[1]
        n = 4 + k
        chain = zigzag((1.55, y - 0.15), n, 0.55)
        c.path([(1.05, y + 0.1), *chain], color="ink", width=1.0)
        c.text((0.72, y + 0.12), "HO", color=FAMILY["alcohol"])
        p, q = g.at(-1, 4.5 - k - 0.24), g.at(math.log10(s), 4.5 - k + 0.24)
        c.polygon([p, (q[0], p[1]), q, (p[0], q[1])], fill=FAMILY["alcohol"], color=None)
        c.text((q[0] + 0.1, y), STRUT + f"{s:g}", pos="right", gap=0)
    ratios = [a[1] / b[1] for a, b in itertools.pairwise(GO)]
    assert all(2.8 < r < 3.9 for r in ratios), ratios
