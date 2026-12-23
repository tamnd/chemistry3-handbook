"""S15, Chapter 2, fig:doz-molecule-opened. One molecule of oxygen and its two atoms."""

from _s15 import MARK, page

from chb.figlib import chem as ch
from chb.figlib import figure

SIZE = (4.8, 1.3)


@figure("s15-02-molecule-opened", size=SIZE, kind="particles",
        alt="Left: one molecule of oxygen, two red balls that touch, with the words 1 molecule O2. An arrow leads to the right: two single red balls, with the words 2 atoms O.")
def opened(c):
    page(c, *SIZE)
    ch.molecule(c, (2.7, 2.1), "O2", r=0.62)
    c.arrow((5.0, 2.1), (7.1, 2.1), color=MARK, width=1.1)
    for x in (8.6, 10.6):
        ch.molecule(c, (x, 2.1), "O", r=0.62)
    c.label((2.7, 0.6), r"1\ \text{molecule}\ \mathrm{O_2}", pos="center")
    c.label((9.6, 0.6), r"2\ \text{atoms}\ \mathrm{O}", pos="center")
