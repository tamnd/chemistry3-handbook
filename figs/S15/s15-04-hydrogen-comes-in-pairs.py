"""S15, Chapter 4, fig:kar-hydrogen-comes-in-pairs. One H2 goes into two HCl, and one O2 into two H2O."""

from _s15 import MARK, page

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

ch.conserved({"H2": 1, "Cl2": 1}, {"HCl": 2})
ch.conserved({"H2": 2, "O2": 1}, {"H2O": 2})


@figure("s15-04-hydrogen-comes-in-pairs", size=(FULL, 1.9), kind="particles",
        alt="Left: one molecule H2 with a dashed cut between its two atoms, and two arrows to two molecules HCl. Each gets one H. Right: one molecule O2 with a cut, and two arrows to two molecules H2O. Each gets one O.")
def pairs(c):
    page(c, FULL, 1.9)
    c.segment((6.73, 0.4), (6.73, 4.6), color="muted", width=0.5)
    for x, one, new, part in ((0.0, "H2", "HCl", "one H for each"), (6.9, "O2", "H2O", "one O for each")):
        ch.molecule(c, (x + 1.4, 2.6), one, r=0.55)
        c.segment((x + 1.4, 1.75), (x + 1.4, 3.45), color=MARK, width=1.1, dash="dashed")
        c.label((x + 1.4, 1.35), r"1\ " + ch.tex(one), pos="center")
        for y in (3.7, 1.5):
            c.arrow((x + 2.4, 2.6 + 0.2 * (1 if y > 2.6 else -1)), (x + 4.0, y), color=MARK, width=1.1)
            ch.molecule(c, (x + 5.05, y), new, r=0.5)
        c.label((x + 5.05, 0.6), r"2\ " + ch.tex(new), pos="center")
        c.text((x + 2.1, 0.6), part, color=MARK)
