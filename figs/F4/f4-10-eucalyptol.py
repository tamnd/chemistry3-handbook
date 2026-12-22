"""F4, Chapter 10, fig:rin-eucalyptol. The frame bicyclo[2.2.2]octane, and eucalyptol with an oxygen at place 2."""

from _f4_hetero import beside
from _f4_ring import COUNT, MARK, MINUS, page, skeleton
from chb.figlib import FULL, figure, molecules

FRAME, MOL = (molecules.structure(f"structures/{n}.yaml") for n in ("bicyclo-2-2-2-octane", "eucalyptol"))
BOTH = ((FRAME, (6, 7, 8, 3, 4, 5, 1, 2)), (MOL, (5, 4, 2, 9, 8, 7, 11, 10)))            # the atoms of places 1 to 8
PAIRS = ((1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 1), (1, 7), (7, 8), (8, 4))
for mol, w in BOTH:
    assert all(w[b - 1] - 1 in mol._near(w[a - 1] - 1) for a, b in PAIRS)
METHYL = {n + 1: next(k for k, m in enumerate(BOTH[1][1], 1) if m - 1 in MOL._near(n)) for n in range(len(MOL.atoms)) if n + 1 not in BOTH[1][1]}
assert sorted(METHYL.values()) == [1, 3, 3] and MOL.atoms[3].symbol == "O" and MOL.formula == "C10H18O"


@figure("f4-10-eucalyptol", size=(FULL, 2.3), aspect="auto", kind="structure",
        alt="Bicyclo[2.2.2]octane, a cage with eight corners. Head 1 is on the right and head 4 on the left. 2 and 3 are on top, 5 and 6 below, 7 and 8 in "
            "the middle. Eucalyptol is the same cage. Place 2 is an oxygen, and methyl groups are at 1, 3 and 3.")
def eucalyptol(c):
    page(c, FULL, 2.3)
    for (mol, w), x, name, note in zip(BOTH, (3.3, 9.9), ("bicyclo[2.2.2]octane", "eucalyptol"), ("eight carbon atoms", "oxygen at 2, methyl groups at 1, 3 and 3"),
                                       strict=True):
        d = skeleton(c, mol, (x, 3.6 if mol is MOL else 3.45), 1.15, letters=tuple(METHYL) if mol is MOL else ())
        where = dict(zip(range(1, 9), (0, 60, 120, 180, 240, 300, 60, 120), strict=True))
        if mol is MOL:
            where |= {1: 285, 2: 235, 3: 300, 4: 180}
        inks = {n: (MINUS if k == 2 else COUNT if k in (1, 3) else "mutedtext") if mol is MOL else "mutedtext" for k, n in enumerate(w, 1)}
        beside(c, d, {n: (str(k), where[k]) for k, n in enumerate(w, 1)}, inks, d=0.32, size="small")
        c.text((x, 1.0), rf"\strut \textbf{{{name}}}", color=MARK)
        c.text((x, 0.45), rf"\strut {note}", color="mutedtext")
