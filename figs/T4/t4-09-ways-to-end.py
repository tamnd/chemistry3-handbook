"""T4, Chapter 9, fig:crk-ways-to-end. Two radicals meet: three ways to end the chain of ethane."""

from _t4_09 import FULL, figure, molecules, page, step, words

H = 2.7
WAYS = [("two-ethyl-radicals-meet", "butane", 1.3), ("methyl-and-ethyl-radicals-meet", "propane", 1.3), ("one-ethyl-radical-takes-from-the-other", "ethane and ethene", 1.15)]
SIDE = molecules._side


def outward(mol, i, dots):
    """The hydrogens of a radical stand away from the other radical, so that its dot is beside the carbon atom."""
    return "down" if mol._near(i) and dots else SIDE(mol, i, dots)


@figure("t4-09-ways-to-end", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Three rows with two radicals and half-arrows. Two ethyl radicals give butane. A methyl and an ethyl radical give propane. In the third "
            "row one ethyl radical takes a hydrogen atom of the other one, and ethane and ethene come out.")
def views(c):
    page(c, FULL, H)
    for k, (name, what, bond) in enumerate(WAYS):
        y = 5.9 - 2.2 * k
        m = step(name)
        molecules._side = outward
        try:
            molecules.state(c, m, 1, (0.8, y), bond=bond, letters="all")
        finally:
            molecules._side = SIDE
        c.path([(7.3, y), (8.0, y)], color="ink", width=0.9, arrow="->")
        d = molecules.state(c, m, 2, (8.85, y), bond=0.8 if k == 2 else 1.05, letters="all")
        words(c, (d.box[0] + d.box[2]) / 2, y - 0.85, what)
