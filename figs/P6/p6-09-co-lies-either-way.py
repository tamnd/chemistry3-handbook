"""P6, Chapter 9, fig:lef-co. A layer of solid carbon monoxide in which about a quarter of the molecules lies the wrong way."""

from _p6_09 import FULL, GREY, MANY, SMALL, elements, page, random, words
from chb.figlib import figure


@figure("p6-09-co-lies-either-way", size=(FULL, 2.2), kind="crystal",
        alt="Five rows of ten rods, each with a dark carbon atom and a red oxygen atom. In most rods the oxygen atom is on the right. In "
            "twelve of the fifty, chosen by random numbers and marked with a ring, it is on the left.")
def f(c):
    page(c, FULL, 2.2)
    turned = set(random.Random(7).sample(range(50), 12))
    for i in range(50):
        x, y = 1.05 + 1.26 * (i % 10), 4.95 - 0.92 * (i // 10)
        k = -1 if i in turned else 1
        if i in turned:
            c.circle((x, y), 0.47, color=MANY, width=1.3)
        c.segment((x - 0.2, y), (x + 0.2, y), width=2.4)
        elements.atom(c, (x - 0.21 * k, y), "C", r=0.19, show="none")
        elements.atom(c, (x + 0.21 * k, y), "O", r=0.19, show="none")
    words(c, 6.73, 0.4, "Dark: carbon. Red: oxygen. A ring marks a molecule that lies the wrong way, 12 of 50.", size=SMALL, color=GREY)
