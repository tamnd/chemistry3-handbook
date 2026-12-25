"""F7, Chapter 12, fig:brk-three-ways. An octahedron long along x, along y and along z, and the turn by 120 degrees that carries one into the next."""

from _f7 import mark
from _f7_11 import axes
from _f7_12 import SIX, TURN, page, paint, six

from chb.figlib import FULL, figure


@figure("f7-12-three-ways-to-get-long", size=(FULL, 2.7), kind="structure",
        alt="Three octahedra in a row. In the first the two far ligands lie on the axis x, in the second on y, in the third on z. Each far ligand has a ring. Between the pictures stand arrows with the filled triangle of a turn by 120 degrees.")
def ways(c):
    page(c, FULL, 2.7)
    for k, n in enumerate("xyz"):
        x = 2.0 + 4.75 * k
        places = tuple(tuple(a * (1.34 if q[k] else 0.9) for a in q) for q in SIX)
        far = tuple(j for j, q in enumerate(SIX) if q[k])
        v = (38, 22, 1.3, (x, 3.75))
        paint(axes(c, v, 1.78, off=0.16) + six(c, v, places, far=far))
        c.text((x, 0.7), f"long along {n}", size="small", tick=True)
        if k:
            c.arrow((x - 2.75, 4.95), (x - 2.0, 4.95), color=TURN, width=1.6)
            mark(c, (x - 2.38, 5.3), 3, r=0.17)
