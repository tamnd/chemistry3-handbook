"""S15, Chapter 3, fig:tbl-bracket-opened. The bracket of Ca(OH)2 as two open bags."""

from _s15 import BUILDS, MARK, bag, page

from chb.figlib import FULL, elements, figure


@figure("s15-03-bracket-opened", size=(FULL, 1.6), kind="drawing",
        alt="The formula Ca(OH)2 on the left. On the right one atom of Ca and two open bags. In each bag are one O and one H. Under them: one Ca, two O, two H.")
def f(c):
    page(c, FULL, 1.6)
    c.label((2.0, 2.1), r"\mathrm{Ca(OH)_2}", pos="center", size="LARGE")
    c.arrow((3.9, 2.1), (5.3, 2.1), color=MARK, width=1.2)
    elements.atom(c, (6.6, 2.1), "Ca", r=0.6)
    for x in (9.1, 11.7):
        bag(c, x, 1.0, w=2.1, h=2.3, colour=BUILDS, open_top=True)
        elements.atom(c, (x - 0.36, 1.85), "O", r=0.42)
        elements.atom(c, (x + 0.42, 1.75), "H", r=0.34)
    c.text((6.6, 0.45), "one Ca")
    c.text((10.4, 0.45), "two times the bag: two O and two H", color=BUILDS)
