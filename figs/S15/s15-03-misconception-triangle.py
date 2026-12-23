"""S15, Chapter 3, fig:tbl-misconception-triangle. A triangle to cover with a finger, and the map, with the same question."""

from _s15 import GREY, MARK, link, page
from _s15_03 import place, words

from chb.figlib import FULL, figure, tint


@figure("s15-03-misconception-triangle", size=(FULL, 2.7), kind="drawing",
        alt="The question: how many molecules are in 4.0 g of sugar? On the left a triangle with m above, n and M below. It has no place for the number of molecules. On the right the map with mass, moles and particles, and two arrows that go through the middle.")
def f(c):
    page(c, FULL, 2.7)
    c.text((6.73, 6.4), "How many molecules are in 4.0 g of sugar?", pos="center", size="large")
    c.path([(0.3, 2.1), (4.3, 2.1), (2.3, 5.3)], closed=True, width=1.1, fill=tint(GREY, 0.9))
    c.segment((1.3, 3.7), (3.3, 3.7), width=0.9)
    c.segment((2.3, 3.7), (2.3, 2.1), width=0.9)
    c.label((2.3, 4.3), "m", pos="center", size="Large")
    c.label((1.5, 2.8), "n", pos="center", size="Large")
    c.label((3.1, 2.8), "M", pos="center", size="Large")
    words(c, 2.3, 1.4, ["It gives $n$.", "Where is $N$?"])
    a = place(c, 6.2, 4.8, 1.8, 0.9, "mass", "m")
    b = place(c, 9.15, 3.55, 1.9, 0.9, "moles", "n", colour=MARK, strong=True)
    d = place(c, 11.95, 4.8, 2.5, 0.9, "particles", "N")
    link(c, a, b)
    link(c, b, d)
    c.label((7.2, 3.8), r"{\div}\,M", pos="center", color=MARK)
    c.label((11.3, 3.8), r"{\times}\,N_\mathrm{A}", pos="center", color=MARK)
    words(c, 9.15, 1.4, ["Two steps, and the middle place", "has a name: moles of sugar."])
    c.segment((4.85, 0.6), (4.85, 5.7), color="muted", width=0.5)
