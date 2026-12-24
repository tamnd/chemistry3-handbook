"""B1, Chapter 4, fig:pep-ruler. The 75 bonds C-N between the residues of 1UBQ on a ruler, beside a single and a double bond."""

from collections import Counter

import numpy as np
from _b1 import STRUT, page
from _b1_04 import OPEN, backbone
from chb.figlib import FULL, figure


@figure("b1-04-bond-length-ruler", size=(FULL, 2.3), kind="graph",
        alt="A ruler from 1.26 to 1.48 angstrom. Seventy-five small discs are stacked over it in steps of 0.005, most of them between 1.30 and 1.34, with their "
            "mean at 1.319. A mark at 1.28 is a double bond C=N, and a mark at 1.47 is the single bond of methylamine. No disc is near the "
            "single bond.")
def draw(c):
    page(c, FULL, 2.3)
    a, _ = backbone()
    long = np.array([np.linalg.norm(a[i]["C"] - a[i + 1]["N"]) for i in range(1, 76)])
    assert f"{long.mean():.3f} {long.min():.3f} {long.max():.3f}" == "1.319 1.280 1.360"
    def at(v):
        return 0.6 + 12.2 * (v - 1.26) / 0.22
    y = 1.35
    c.segment((at(1.26), y), (at(1.48), y), color="ink", width=1.1)
    for k in range(23):
        v = 1.26 + 0.01 * k
        c.segment((at(v), y), (at(v), y - (0.16 if k % 2 == 0 else 0.09)), color="ink", width=0.9)
        if k % 4 == 0:
            c.text((at(v), y - 0.16), f"{v:.2f}", pos="below", gap=3)
    c.text((6.7, 0.4), STRUT + "length of the bond, Å", color="mutedtext")
    for k, n in sorted(Counter(round(v / 0.005) for v in long).items()):
        for j in range(n):
            c.circle((at(0.005 * k), y + 0.17 + 0.235 * j), 0.105, n=30, fill=OPEN, color="white", width=0.4)
    for v, one, two in ((1.28, "double bond", "C=N"), (1.469, "single bond", "in methylamine")):
        c.path([(at(v) - 0.12, y + 2.62), (at(v), y + 2.4), (at(v) + 0.12, y + 2.62)], fill="ink", color=None, closed=True)
        c.segment((at(v), y), (at(v), y + 2.5), color="ink", width=1.0, dash="dashed")
        c.text((at(v), y + 3.3), STRUT + one)
        c.text((at(v), y + 2.9), STRUT + two)
    c.text((at(1.349), y + 1.9), STRUT + "75 links, mean 1.319 Å", pos="right", color=OPEN, gap=0)
