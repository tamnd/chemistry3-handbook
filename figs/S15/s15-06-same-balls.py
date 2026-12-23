"""S15, Chapter 6, fig:lou-same-balls. Two hydrogen molecules and one of oxygen, and the two molecules of water from the same atoms."""

from _s15 import MARK, page
from _s15_03 import turn_of
from _s15_06 import eq, mol, write

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

LEFT = [("H2", 1.5, 3.1), ("H2", 4.3, 2.0), ("O2", 3.4, 3.2)]
RIGHT = [("H2O", 9.0, 2.9), ("H2O", 11.7, 2.3)]
ch.conserved({"H2": 2, "O2": 1}, {"H2O": 2})


@figure("s15-06-same-balls", size=(FULL, 1.95), kind="particles",
        alt="Left a box with two molecules of hydrogen and one of oxygen: 4 atoms of H and 2 atoms of O. An arrow. Right a box with two molecules of water: again 4 atoms of H and 2 atoms of O. "
            "Under them the equation 2 H2 plus O2 to 2 H2O.")
def f(c):
    page(c, FULL, 1.95)
    for x0, things in ((0.3, LEFT), (7.6, RIGHT)):
        ch.box(c, x0, 1.45, x0 + 5.6, 4.0)
        for k, (s, x, y) in enumerate(things):
            mol(c, x, y, s, 0.36, turn_of(k + 1) if s != "H2O" else 25 * k - 10)
        c.text((x0 + 2.8, 4.4), "4 atoms of H, 2 atoms of O")
    c.arrow((6.2, 2.75), (7.3, 2.75), color=MARK, width=1.6)
    write(c, 6.75, 0.65, eq("2 H2 + O2 -> 2 H2O"), "Large")
