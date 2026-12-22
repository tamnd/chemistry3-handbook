"""F4, Chapter 10, fig:rin-sugar. Oxane and oxolane, and the same rings in glucose and in sucrose."""

from chb.figlib import FULL, figure, molecules

from _f4_hetero import floor, places
from _f4_ring import COUNT, MARK, bonded, page, skeleton, turned

OXANE, OXOLANE, GLUCOSE, SUCROSE = (molecules.structure(f"structures/{n}.yaml") for n in ("oxane", "oxolane", "alpha-d-glucose", "sucrose"))
SHOWN = ((OXANE, ((4, 5, 6, 1, 2, 3),), (1.35, 4.1), 0.75, 30, "oxane"), (OXOLANE, ((4, 5, 1, 2, 3),), (1.35, 1.35), 0.75, 0, "oxolane"),
         (GLUCOSE, ((7, 2, 3, 4, 5, 6),), (4.75, 2.95), 0.75, 0, "glucose"),
         (SUCROSE, ((10, 9, 18, 16, 14, 11), (4, 5, 20, 22, 3)), (10.1, 2.95), 0.75, 0, "sucrose"))
assert SUCROSE.formula == "C12H22O11" and GLUCOSE.formula == "C6H12O6"


@figure("f4-10-sugar-rings", size=(FULL, 2.15), aspect="auto", kind="structure",
        alt="On the left oxane, a ring of six with one oxygen, and oxolane, a ring of five with one oxygen. In the middle glucose with a ring of "
            "six like oxane. On the right sucrose, where a ring of six and a ring of five are joined by an oxygen atom.")
def sugar_rings(c):
    page(c, FULL, 2.15)
    for mol, rings, p, bond, deg, name in SHOWN:
        d = skeleton(c, turned(mol, deg), p, bond)
        for w in rings:
            assert places(mol, bonded(mol, list(w))) == [1] and mol.atoms[w[0] - 1].symbol == "O"
            floor(c, [d.atom(n) for n in w], COUNT if len(w) == 6 else MARK)
        low = 2.95 if name == "oxane" else 0.35
        c.text((p[0], low), rf"\strut \textbf{{{name}}}", color={"oxane": COUNT, "oxolane": MARK}.get(name, "ink"))
