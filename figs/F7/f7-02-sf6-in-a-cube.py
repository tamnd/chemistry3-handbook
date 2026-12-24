"""F7, Chapter 2, fig:knd-sf6-cube. Sulfur hexafluoride in a cube, with one kind of axis in each picture."""

import itertools
import math

from _f7 import TURN, axis, move, page
from _f7_01 import box
from _f7_02 import read

from chb.figlib import FULL, figure, models

KINDS = (("C4", 6, 4, [(1, 0, 0), (0, 1, 0), (0, 0, 1)], 1.0, "through the faces"), ("C3", 8, 3, [(1, s, t) for s in (1, -1) for t in (1, -1)], math.sqrt(3), "through the corners"),
         ("C2'", 6, 2, [(1, 1, 0), (1, -1, 0), (1, 0, 1), (1, 0, -1), (0, 1, 1), (0, 1, -1)], math.sqrt(2), "through the edges"))


@figure("f7-02-sf6-in-a-cube", size=(FULL, 2.5), kind="molecule-3d",
        alt="Sulfur hexafluoride in three cubes, with the fluorine atoms at the middles of the faces. First: three axes with squares go through the fluorine atoms. Second: four axes with triangles go through the corners. Third: six axes with lenses go through the middles of the edges.")
def three(c):
    page(c, FULL, 2.5)
    mol, xyz = read("sulfur-hexafluoride")
    d = float(abs(xyz).max())
    for k, (name, count, n, ways, reach, words) in enumerate(KINDS):
        x = 2.2 + 4.52 * k
        v = (24, 20, 0.57, (x, 3.4))
        more = models.pieces(c, mol, *v, xyz=xyz)
        for w in ways:
            w = tuple(s * t for s, t in zip(w, (1, 1, 1), strict=True))
            more += axis(c, w, n, *v, half=reach * d + (0.95 if n != 2 else 0.6))
        c.fixed = 1.0
        box(c, (d, d, d), v, faces=False, more=more)
        c.label((x - 1.65, 0.4), move(name, count), pos="center", color=TURN)
        c.text((x + 0.4, 0.4), words, size="footnotesize")
        if k:
            c.segment((x - 2.26, 0.2), (x - 2.26, 6.1), color="light", width=0.7)
    assert len(list(itertools.chain(*(ways for *_, ways, _, _ in KINDS)))) == 13
