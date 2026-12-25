"""M1, Chapter 4, fig:stg-salt-with-two-ends. The two ions of the salt of nylon 6,6."""

import copy

from _m1_04 import page, words

from chb.figlib import FULL, figure, molecules
from chb.figlib.tikz import Canvas


def ion(c, name, charge, x, y, bond=0.68):
    """The record of a molecule with two ends that both have a charge, with its middle at (x, y)."""
    mol = copy.deepcopy(molecules.structure(f"structures/{name}.yaml"))
    ends = [i for i, a in enumerate(mol.atoms) if (a.symbol == "N" if charge > 0 else a.symbol == "O" and a.h)]
    assert len(ends) == 2
    for i in ends:
        mol.atoms[i].charge = min(charge, 0)
        mol.atoms[i].h += charge
    mol._free = lambda i: 0                                  # no dots: the plus is set by hand, just over the N
    b = molecules.skeletal(Canvas(), mol, bond=bond).box
    d = molecules.skeletal(c, mol, at=(x - (b[0] + b[2]) / 2, y - (b[1] + b[3]) / 2), bond=bond)
    if charge > 0:
        for i in ends:
            c.label((d.at[i][0], d.at[i][1] + 0.3), r"\scriptstyle +", pos="center", color="series1")
    return d


@figure("m1-04-salt-with-two-ends", size=(FULL, 1.75), kind="structure",
        alt="Left: the ion of hexanedioic acid, a chain of six carbon atoms with a negative oxygen atom at each end. Right: the ion of hexane-1,6-diamine, a chain of six carbon atoms with a positive "
            "NH3 group at each end. Under them: two minus and two plus.")
def salt(c):
    page(c, FULL, 1.75)
    ion(c, "hexanedioic-acid", -1, 3.1, 2.75)
    ion(c, "hexane-1-6-diamine", 1, 10.2, 2.75)
    words(c, 3.1, 0.95, "from the acid")
    words(c, 10.2, 0.95, "from the amine")
    words(c, 3.1, 0.4, "two negative charges", colour="mutedtext")
    words(c, 10.2, 0.4, "two positive charges", colour="mutedtext")
