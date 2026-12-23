"""S13, Chapter 3, fig:zed-atom-takes-one. A chlorine atom becomes a chloride ion."""

from _s13 import ELECTRON, electron, page
from _s13_03 import atom

from chb.figlib import FULL, figure


@figure("s13-03-atom-takes-one", size=(FULL, 2.45), kind="particles",
        alt=("On the left a chlorine atom with 17 plus in the nucleus and 17 electrons on rings of 2, 8 and 7, and one more electron "
             "comes in. On the right the nucleus still has 17 plus, and there are 18 electrons on rings of 2, 8 and 8. The charges "
             "are 17 minus 17 is 0, and 17 minus 18 is minus 1."))
def take(c):
    page(c, FULL, 2.45)
    atom(c, 3.3, 3.7, 17, (2, 8, 7), first=0.72, step=0.6, r=0.12, nucleus=0.38)
    atom(c, 10.2, 3.7, 17, (2, 8, 8), first=0.72, step=0.6, r=0.12, nucleus=0.38)
    electron(c, 0.4, 5.3, 0.12)
    c.arrow((0.6, 5.2), (1.65, 4.7), color=ELECTRON, width=1.0)
    c.text((0.3, 5.75), "one more", pos="right", gap=0, size="footnotesize", color=ELECTRON)
    c.arrow((5.8, 3.7), (7.7, 3.7), color="ink", width=1.2)
    for x, name, sums in ((3.3, "chlorine atom, Cl", "17 − 17 = 0"), (10.2, r"chloride ion, $\mathrm{Cl^-}$", "17 − 18 = −1")):
        c.text((x, 0.95), name, pos="center")
        c.text((x, 0.4), sums, pos="center", size="footnotesize", color="mutedtext")
