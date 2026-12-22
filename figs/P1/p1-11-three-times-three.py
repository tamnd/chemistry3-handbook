"""P1, Chapter 11, fig:sha-three-times-three. Three formulas AX3 look alike on paper, and are three shapes in space."""

from _p1_11 import MARK

from chb.figlib import FULL, domains, figure, molecules

ROWS = (("B", "F", "boron-trifluoride", 0, 20, 20, "flat triangle"),
        ("N", "H", "ammonia", 1, 100, 14, "low pyramid"),
        ("Cl", "F", "chlorine-trifluoride", 2, 38, 10, "the letter T"))
MOLS = [molecules.structure(p) for p in ("structures/boron-trifluoride.yaml", "structures/ammonia.yaml", "structures/chlorine-trifluoride.yaml")]
for (_, _, name, lone, *_), _mol in zip(ROWS, MOLS, strict=True):
    _centre = next(i for i in range(1, 5) if len(_mol.neighbours(i)) == 3) if name != "ammonia" else 1
    assert sum(n for _, n in [(0, len(domains.lone(_mol)[_centre][0]) if _centre in domains.lone(_mol) else 0)]) == lone, name


@figure("p1-11-three-times-three", size=(FULL, 2.75), panels=3, share=False, kind="molecule-3d",
        alt="Above, BF3, NH3 and ClF3 as they are written fast on paper: one letter in the middle and three round it, three "
            "times the same star. Below, the models: boron trifluoride is a flat triangle, ammonia a low pyramid with one lone "
            "pair, and chlorine trifluoride a T with two lone pairs.")
def three_times_three(*panels):
    for c, (centre, end, _, _, turn, tilt, words), mol in zip(panels, ROWS, MOLS, strict=True):
        for x, y in ((0, 1), (0.87, -0.5), (-0.87, -0.5)):
            c.segment((0.3 * x, 3.1 + 0.3 * y), (0.62 * x, 3.1 + 0.62 * y), width=1.0)
            c.text((0.88 * x, 3.1 + 0.88 * y), end, pos="center")
        c.text((0, 3.1), centre, pos="center")
        domains.molecule(c, mol, turn=turn, tilt=tilt, scale=0.72)
        c.text((0, -1.75), words, pos="center", color=MARK)
