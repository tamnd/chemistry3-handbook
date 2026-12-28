"""T3, Chapter 3, fig:cta-salt-or-metal. The same mass, and not the same thing."""

from _t3 import GONE, heap, page, ruler, says, words

from chb.figlib import figure


@figure("t3-03-salt-or-metal", size=(5.3, 2.7), kind="drawing",
        alt="Two equal heaps of ten hatched squares, one kilogram each. Under the left one stands table salt, E times Q with Q of 1. Under the right one stands a salt of a poisonous metal, Q somewhere between 100 and 1000.")
def two(c):
    page(c, 5.3, 2.7)
    a, floor = 0.5, 3.1
    for x, name, q in ((3.5, "table salt", "Q = 1"), (9.9, "a salt of a poisonous metal", "Q between 100 and 1000")):
        heap(c, x, floor, 1.0, 0.1, a)
        words(c, x, floor + 2.5, "1 kg", colour=GONE)
        words(c, x, floor - 0.5, name)
        words(c, x, floor - 1.05, q, colour="mutedtext")
    words(c, 6.7, 3.9, ["the same E"], colour="ink")
    ruler(c, 0.3, 0.25, "100 g", 0.3)
    says(c, 13.2, 0.4, "claimed values of Q, no scale shows them")
