"""F1, Chapter 11, fig:cha-quanta-count. The 126 ways of five packets on five places, sorted into seven kinds."""

from _f1_11 import HEAVY, LIGHT, MARK
from _f1_11d import KINDS5

from chb.figlib import FULL, figure, tint

ORDER = ((5, 0, 0, 0, 0), (4, 1, 0, 0, 0), (3, 2, 0, 0, 0), (3, 1, 1, 0, 0), (2, 2, 1, 0, 0), (2, 1, 1, 1, 0), (1, 1, 1, 1, 1))


@figure("f1-11-quanta-count", size=(FULL, 2.7), kind="drawing",
        alt="Seven columns. Each has a picture of five places with five packets, the richest place first, and a bar above it for the number of ways: "
            "5 for 5 0 0 0 0, 20 for 4 1 0 0 0, 20 for 3 2 0 0 0, 30 for 3 1 1 0 0, 30 for 2 2 1 0 0, 20 for 2 1 1 1 0, and 1 for 1 1 1 1 1.")
def quanta_count(c):
    assert set(ORDER) == set(KINDS5) and sum(map(len, KINDS5.values())) == 126
    for i, kind in enumerate(ORDER):
        x0, n = 2.1 * i, len(KINDS5[kind])
        fair = kind == (1, 1, 1, 1, 1)
        c.polygon([(x0 + 0.2, 0), (x0 + 1.3, 0), (x0 + 1.3, 0.085 * n), (x0 + 0.2, 0.085 * n)], fill=MARK if fair else LIGHT, color="none", width=0)
        c.text((x0 + 0.75, 0.085 * n + 0.28), str(n), pos="center", color=MARK if fair else "ink")
        c.segment((x0 - 0.1, 0), (x0 + 1.6, 0), color="muted", width=0.8)
        for k, m in enumerate(kind):
            x = x0 + 0.3 * k
            c.segment((x + 0.02, -2.1), (x + 0.28, -2.1), color="ink", width=1.0)
            for j in range(m):
                y = -2.05 + 0.3 * j
                c.polygon([(x + 0.03, y), (x + 0.27, y), (x + 0.27, y + 0.24), (x + 0.03, y + 0.24)], fill=HEAVY, color=tint(HEAVY, 0.6), width=0.3)
    c.text((-0.35, 1.3), "ways", pos="left", gap=0)
    c.text((-0.35, -1.3), "kind", pos="left", gap=0)
