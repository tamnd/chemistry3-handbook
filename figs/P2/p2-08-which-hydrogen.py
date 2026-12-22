"""P2, Chapter 8, fig:pro-which-hydrogen. The hydrogen atoms of ethanoic acid and of ethanol; only one of the ten leaves in water."""

from _p2_08 import _along, acid_atoms, sticks

from chb.figlib import FULL, figure


def ethanol_atoms():
    """The atoms of ethanol, flat, in angstroms, and their bonds; the H atom on oxygen is the last one."""
    c2, c1 = (0.0, 0.0), _along((0, 0), 210, 1.52)
    o = _along(c2, -30, 1.43)
    atoms = [("C", *c2), ("C", *c1), ("O", *o), *(("H", *_along(c1, a, 1.09)) for a in (120, 210, 300)),
             *(("H", *_along(c2, a, 1.09)) for a in (60, 120)), ("H", *_along(o, 30, 0.97))]
    return atoms, [(0, 1, 1), (0, 2, 1), (1, 3, 1), (1, 4, 1), (1, 5, 1), (0, 6, 1), (0, 7, 1), (2, 8, 1)]


@figure("p2-08-which-hydrogen", size=(FULL, 1.75), kind="particles",
        alt="Two molecules of balls and sticks. Ethanoic acid has three hydrogen atoms on a carbon atom and one on an oxygen atom, and that one is "
            "coloured: it leaves in water. Ethanol has five hydrogen atoms on carbon and one on oxygen, also coloured, and that one stays.")
def which_hydrogen(c):
    acid, bonds = acid_atoms()
    acid, bonds = [*acid, ("H", *_along(acid[-1][1:], 30, 0.97))], [*bonds, (6, 7, 1)]
    alcohol, others = ethanol_atoms()
    for x, atoms, links, h, name, words in ((4.4, acid, bonds, 4, "ethanoic acid", "This one leaves in water."),
                                            (15.4, alcohol, others, 6, "ethanol", "This one stays. Why?")):
        assert sum(a[0] == "H" for a in atoms) == h
        last = len(atoms) - 1
        pts = sticks(c, atoms, links, at=(x, 4.0), scale=1.45, moving=(last,))
        c.text((x - 0.4, 0.4), name, pos="center")
        c.text((pts[last][0] - 0.1, pts[last][1] - 1.9), words, pos="center", color="accent")
        c.arrow((pts[last][0], pts[last][1] - 1.5), (pts[last][0], pts[last][1] - 0.55), color="accent", width=0.9)
