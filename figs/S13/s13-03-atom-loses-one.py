"""S13, Chapter 3, fig:zed-atom-loses-one. A sodium atom becomes a sodium ion."""

from _s13 import ELECTRON, electron, page
from _s13_03 import atom

from chb.figlib import FULL, figure


@figure("s13-03-atom-loses-one", size=(FULL, 2.45), kind="particles",
        alt=("On the left a sodium atom with 11 plus in the nucleus and 11 electrons on rings of 2, 8 and 1. An arrow leads to the "
             "right. There the nucleus still has 11 plus, and only 10 electrons are left on rings of 2 and 8. One electron is far "
             "away. The charges are 11 minus 11 is 0, and 11 minus 10 is plus 1."))
def lose(c):
    page(c, FULL, 2.45)
    atom(c, 2.5, 3.7, 11, (2, 8, 1), first=0.72, step=0.6, r=0.12, nucleus=0.38)
    atom(c, 8.7, 3.7, 11, (2, 8), first=0.72, step=0.6, r=0.12, nucleus=0.38)
    c.arrow((4.9, 3.7), (6.8, 3.7), color="ink", width=1.2)
    electron(c, 12.6, 4.9, 0.12)
    c.arrow((10.5, 4.3), (12.3, 4.83), color=ELECTRON, width=1.0)
    c.text((12.2, 5.35), "gone", pos="center", size="footnotesize", color=ELECTRON)
    for x, name, sums in ((2.5, "sodium atom, Na", "11 − 11 = 0"), (8.7, r"sodium ion, $\mathrm{Na^+}$", "11 − 10 = +1")):
        c.text((x, 0.95), name, pos="center")
        c.text((x, 0.4), sums, pos="center", size="footnotesize", color="mutedtext")
