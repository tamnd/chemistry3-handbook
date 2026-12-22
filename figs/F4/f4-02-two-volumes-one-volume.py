"""F4, Chapter 2, fig:sym-two-volumes. Two boxes of hydrogen for one box of oxygen, with the same number of molecules in each."""

from _f4_signs import MARK, STRUT, page

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

EACH = 5
BEFORE = {"H2": 2 * EACH, "O2": EACH}
ch.conserved(BEFORE, {"H2O": 2 * EACH})


@figure("f4-02-two-volumes-one-volume", size=(FULL, 1.75), aspect="auto", kind="particles",
        alt=f"Three boxes of one size. Two have hydrogen in them and one has oxygen, with {EACH} molecules in each box. So there are "
            f"{2 * EACH} molecules of hydrogen for {EACH} of oxygen, and {4 * EACH} atoms of hydrogen for {2 * EACH} of oxygen: two to one.")
def two_volumes_one_volume(c):
    page(c, FULL, 1.75)
    for k, (x, gas) in enumerate(((0.3, "H2"), (4.35, "H2"), (9.45, "O2"))):
        v = ch.box(c, x, 1.0, x + 3.7, 3.6)
        ch.fill(c, v, {gas: EACH}, r=0.34, show="symbol", seed=3 + k)
    c.label((8.75, 2.3), "+", pos="center", size="Large")
    c.text((4.2, 4.0), STRUT + "two volumes of hydrogen")
    c.text((11.3, 4.0), STRUT + "one volume of oxygen")
    c.text((4.2, 0.45), STRUT + f"{4 * EACH} atoms of hydrogen", color=MARK)
    c.text((11.3, 0.45), STRUT + f"{2 * EACH} atoms of oxygen", color=MARK)
