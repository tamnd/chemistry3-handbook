"""F7, Chapter 12, fig:brk-gets-long. An octahedron pulled along z, with a turn that stays and a turn that is lost."""

from _f7_11 import arc3, arrow3, axes
from _f7_12 import SIX, TURN, WRONG, cross, hook, left, page, paint, pull, six

from chb.figlib import FULL, figure


@figure("f7-12-octahedron-gets-long", size=(FULL, 2.9), kind="structure",
        alt="Three octahedra. The first one is regular and has 48 moves. The second one is long along z, and a bent arrow round the z axis shows the quarter turn, with a hook. The third one is the same, with a bent arrow round the x axis that carries the upper far ligand toward a near place, with a cross. It has 16 moves.")
def long(c):
    page(c, FULL, 2.9)
    q = 0.13
    for k, x in enumerate((2.1, 6.75, 11.4)):
        v = (24, 18, 1.6, (x, 3.95))
        places = pull(q) if k else SIX
        parts = axes(c, v, 1.62 if k == 0 else 1.5, words=k == 0) + six(c, v, places, far=(0, 1) if k else ())
        if k == 0:
            for s in (1, -1):
                parts += arrow3(c, v, (0, 0, 1.2 * s), (0, 0, 0.32 * s), color=TURN, width=1.8, lift=9)
        if k == 1:
            parts += arc3(c, v, (0, 0, 1), (1, -0.25, 0), 90, 1.22)
        if k == 2:
            parts += arc3(c, v, (1, 0, 0), (0, 0.38, 1), -62, 1.33, color=WRONG)
        paint(parts)
        n = left(places)
        assert n == (16 if k else 48)
        c.text((x, 0.95), ("48 moves", "a quarter turn about z", "a quarter turn about x")[k], size="small", tick=True)
        if k:
            (hook if k == 1 else cross)(c, (x - 0.55, 0.4))
            c.text((x - 0.2, 0.4), "stays" if k == 1 else "is lost", pos="right", gap=0, size="small")
