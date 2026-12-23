"""S14, Chapter 6, fig:shp-centre-by-centre. Ethanol on paper, with a ring round each centre, and as a model."""

from _s14 import page
from _s14_06 import built, flat, mol, near, ringed

from chb.figlib import FULL, figure, models

M = mol("ethanol")


@figure("s14-06-centre-by-centre", size=(FULL, 1.95), kind="molecule-3d",
        alt="Left, the Lewis structure of ethanol: C, C and O in a row, a ring round each of the three, H at the free places and two lone pairs "
            "at O. Right, the model: the chain C, C, O is bent, and each of the three has its bonds in the directions of a tetrahedron.")
def ethanol(c):
    page(c, FULL, 1.95)
    near(c, M, (1, 2, 3), 107.8, by=2)                 # the text has the measured angles, and the record has computed ones
    near(c, M, (2, 3, 9), 105.4, by=2)
    b, y = 1.12, 2.65
    atoms = [("C", 0, 0), ("C", 1, 0), ("O", 2, 0), ("H", -1, 0), ("H", 0, 1), ("H", 0, -1), ("H", 1, 1), ("H", 1, -1), ("H", 3, 0)]
    place = flat(c, (1.75, y), atoms, [(0, 1, 1), (1, 2, 1), (0, 3, 1), (0, 4, 1), (0, 5, 1), (1, 6, 1), (1, 7, 1), (2, 8, 1)], [(2, 90), (2, -90)], bond=b)
    for k, r in ((0, 0.4), (1, 0.4), (2, 0.46)):
        ringed(c, place[k], r)
    full, xyz = models.mo.solid(M)
    built(c, [(a.symbol, p) for a, p in zip(full.atoms, xyz, strict=True)], [(e.a, e.b, 1) for e in full.bonds], turn=-14, tilt=14, scale=1.05, at=(10.0, 2.6))
    c.arrow((6.1, y), (6.8, y), width=1.4)
    c.text((2.9, 0.35), "three centres", size="small")
    c.text((10.0, 0.35), "4 groups at each centre", size="small")
