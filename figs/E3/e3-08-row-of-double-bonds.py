"""E3, Chapter 8. The two carotenoids with their row of eleven double bonds."""

from _e3_08 import FULL, ORANGE, TOMATO, figure, molecules, page, record, words


@figure("e3-08-row-of-double-bonds", size=(FULL, 2.2), aspect="auto", kind="structure",
        alt="Two long molecules. Beta-carotene above has a ring at each end, lycopene below is open at both ends. In each of "
             "them a row of eleven double bonds is marked, with one single bond between each two.")
def row_of_double_bonds(c):
    page(c, FULL, 2.2)
    for name, size, y, title, color, lit in (("beta-carotene", 0.62, 3.9, "beta-carotene, carrot", ORANGE, (2, 3, *range(10, 30))),
                                             ("lycopene", 0.462, 1.45, "lycopene, tomato", TOMATO, range(6, 28))):
        mol = record(name)
        first = mol.xy[0]
        wide = (min(p[0] for p in mol.xy) + max(p[0] for p in mol.xy)) / 2
        molecules.skeletal(c, mol, at=(6.73 + size * (first[0] - wide), y + size * first[1]), bond=size, highlight=tuple(lit))
        words(c, 6.73, y - 1.0 if name == "lycopene" else y - 1.35, title, color=color)
