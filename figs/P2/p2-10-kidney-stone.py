"""P2, Chapter 10, fig:sto-kidney. The supersaturation of calcium oxalate in urine, Prochaska and others 2018, Table 2."""

from _p2_10 import MARK, bar, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

# group: (people, middle, lower quarter, upper quarter) with stones and without
DATA = (("women, study 1", (947, 1.54, 1.00, 2.30), (407, 1.10, 0.69, 1.60)),
        ("women, study 2", (833, 1.64, 1.06, 2.46), (443, 1.03, 0.69, 1.60)),
        ("men, study 3", (728, 1.97, 1.26, 2.87), (417, 1.37, 0.82, 2.16)))
assert all(w[2] < w[1] < w[3] and w[1] > n[1] > 1 for _, w, n in DATA)
assert sum(w[0] + n[0] for _, w, n in DATA) == 3775


@figure("p2-10-kidney-stone", size=(FULL, 2.7), kind="graph",
        alt="Six flat bars on an axis of the saturation ratio from 0 to 3, two for each of three studies. The bars of people "
            "with stones have their middle at 1.54, 1.64 and 1.97. Those of people without stones have it at 1.10, 1.03 and "
            "1.37. A dashed line stands at 1, and all six middles are to the right of it.")
def kidney(c):
    f = pl.Frame(c, (0, 3), (0, 6.6), box=(8.4, 0, 24.0, 6.8))
    f.axes("\\Omega", "", xticks=[0, 1, 2, 3], yticks=[])
    c.segment(f(1, 0), f(1, 6.6), width=1.2, dash="dashed")
    for k, (group, ill, well) in enumerate(DATA):
        y = 5.2 - 2.2 * k
        c.text((0, f(0, y)[1]), group, pos="right", gap=0)
        for d, (n, mid, low, high), words, fill in ((0.45, ill, "stones", tint(MARK, 0.45)), (-0.45, well, "no stones", "#E3E6EA")):
            bar(c, f, low, y + d - 0.32, high, y + d + 0.32, fill)
            c.segment(f(mid, y + d - 0.32), f(mid, y + d + 0.32), width=2.2)
            c.text(f(0, y + d), words, pos="left")
