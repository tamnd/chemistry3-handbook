"""S14, Chapter 7, fig:rng-carbonate. Three drawings of the carbonate ion and its one length."""

import math

from _s14 import page
from _s14_06 import built, flat
from _s14_07 import both_ways

from chb.figlib import FULL, figure

WAY = (90, 210, 330)
END = [(math.cos(math.radians(a)), math.sin(math.radians(a))) for a in WAY]


@figure("s14-07-carbonate-three-drawings", size=(FULL, 1.6), kind="molecule-3d",
        alt="Three drawings of the carbonate ion in brackets with the charge 2 minus, with arrows with two tips between them. The double line goes to the "
            "upper, the left and the right oxygen atom in turn. Right, the ion as a flat model with three equal bonds, 128.6 pm.")
def carbonate(c):
    page(c, FULL, 1.6)
    for n in range(3):
        x, y = 1.35 + 3.15 * n, 2.1
        lone = []
        for k, a in enumerate(WAY):
            lone += [(k + 1, a + d) for d in ((60, -60) if k == n else (90, 0, -90))]
        assert 2 * (len(lone) + 4) == 4 + 3 * 6 + 2
        flat(c, (x, y), [("C", 0, 0)] + [("O", *e) for e in END], [(0, k + 1, 2 if k == n else 1) for k in range(3)], lone, bond=0.92, gap=0.21, size="small")
        for s in (-1, 1):
            c.path([(x + s * 1.12, y + 1.42), (x + s * 1.27, y + 1.42), (x + s * 1.27, y - 1.0), (x + s * 1.12, y - 1.0)], width=1.0)
        c.label((x + 1.32, y + 1.5), r"2-", pos="right", size="footnotesize", gap=0)
        if n:
            both_ways(c, (x - 1.82, y), (x - 1.36, y))
    d, s, x, y = 1.286, 0.98, 11.75, 2.1
    built(c, [("C", (0, 0, 0))] + [("O", (d * a, d * b, 0)) for a, b in END], [(0, k, 1) for k in (1, 2, 3)], scale=s, at=(x, y))
    c.text((x + 0.15, y + 0.72), "128.6", pos="right", size="footnotesize", gap=0)
    c.text((x, 0.3), "three times 128.6 pm", size="small")
    c.text((4.5, 0.3), "three drawings", size="small")
