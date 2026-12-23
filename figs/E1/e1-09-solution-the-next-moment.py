"""E1, Chapter 9, fig:scl-solution-crystal. Solution: the edge of the crust after four hydrogen ions have taken two carbonate ions."""

from _e1 import page, water
from _e1_09 import calcium, crystal, gas, proton

from chb.figlib import WIDE, figure
from chb.figlib import chem as ch

ch.equation({"CaCO3": 2, "H^+": 4}, {"Ca^2+": 2, "CO2": 2, "H2O": 2})


@figure("e1-09-solution-the-next-moment", size=(WIDE, 2.1), kind="particles",
        alt="Left: the edge of a crystal with five calcium and five carbonate ions, and four hydrogen ions in the water above. Right: three calcium and three "
            "carbonate ions are left in the crystal. In the water are two calcium ions, two molecules of carbon dioxide and two molecules of water.")
def edge(c):
    page(c, WIDE, 2.1)
    for x, words in ((0.1, "before"), (5.6, "after")):
        water(c, x, 0.1, x + 5.0, 4.4)
        c.text((x + 2.5, 4.9), words)
    before = crystal(c, 1.45, 0.6, 4, 3, out=((0, 2), (3, 2)))
    for p in ((0.7, 3.2), (1.75, 3.65), (3.0, 3.75), (4.3, 3.1)):
        proton(c, p)
    after = crystal(c, 6.95, 0.6, 4, 3, out=((0, 2), (3, 2), (1, 2), (2, 2), (0, 1), (3, 1)))
    assert len(before) - 2 == 10 and len(after) - 6 == 6
    for p in ((6.25, 2.5), (9.9, 2.6)):
        calcium(c, p)
    for p, turn in (((7.2, 3.6), 20), ((8.6, 3.85), -15)):
        gas(c, p, turn=turn)
    for p, turn in (((7.6, 2.75), 0), ((8.9, 2.85), 40)):
        ch.molecule(c, p, "H2O", r=0.2, turn=turn, show="none")
