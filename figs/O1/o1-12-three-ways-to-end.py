"""O1, Chapter 12, fig:rad-three-ways. Two radicals meet: three ways to end a chain."""

from _o1_12 import page, state, step, way, words

from chb.figlib import FULL, figure, molecules

H = 2.3
WAYS = [("two-chlorine-atoms-meet", "chlorine"), ("methyl-radical-and-chlorine-atom-meet", "chloromethane"), ("two-methyl-radicals-meet", "ethane")]

SIDE = molecules._side


def outward(mol, i, dots):
    """The hydrogens of the right radical stand on its right, so that its dot is beside the carbon atom."""
    return "right" if mol.xy[i][0] > 1 and not mol._near(i) else SIDE(mol, i, dots)


@figure("o1-12-three-ways-to-end", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Three rows with two radicals and two hooks that meet between them. Two chlorine atoms give a chlorine molecule. A methyl radical and a "
            "chlorine atom give chloromethane. Two methyl radicals give ethane.")
def three_ways_to_end(c):
    page(c, FULL, H)
    for k, (name, what) in enumerate(WAYS):
        y = 4.75 - 1.85 * k
        m = step(name)
        molecules._side = outward
        try:
            state(c, m, 1, 1.2, y, bond=1.45, letters="all")
        finally:
            molecules._side = SIDE
        x = way(c, 5.0, y)
        state(c, m, 2, x + 0.6, y, bond=1.15, letters="all")
        words(c, 9.7, y, what, pos="right")
