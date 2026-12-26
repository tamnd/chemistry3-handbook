"""P6, Chapter 9, fig:lef-mixed. A layer of a salt with chloride and bromide ions at random on places of one kind."""

from _p6_09 import FULL, GREY, SMALL, elements, page, random, words
from chb.figlib import figure


@figure("p6-09-mixed-crystal", size=(FULL, 2.3), kind="crystal",
        alt="A layer of a salt, five rows of small potassium ions and large ions in turn. Of the 32 large ions 8 are dark bromide ions at "
            "random places, and 24 are green chloride ions.")
def f(c):
    page(c, FULL, 2.3)
    a, rows, cols = 0.9, 5, 13
    big = [(i, j) for i in range(rows) for j in range(cols) if (i + j) % 2]
    assert len(big) == 32
    dark = set(random.Random(3).sample(big, 8))
    for i in range(rows):
        for j in range(cols):
            p = (1.32 + a * j, 5.25 - a * i)
            if (i, j) in big:
                elements.atom(c, p, "Br" if (i, j) in dark else "Cl", r=0.42)
            else:
                elements.atom(c, p, "K", r=0.25, show="none")
    words(c, 6.73, 0.42, "Small: potassium ions. Large: 24 chloride and 8 bromide ions, set by random numbers.", size=SMALL, color=GREY)
