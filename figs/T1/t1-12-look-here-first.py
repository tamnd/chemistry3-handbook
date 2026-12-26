"""T1, Chapter 12, opening. The chapter in one picture: a purse that is opened once, a purse that is opened each hour, and the purse of
somebody who never signed anything."""

from _t1 import arrow, dotted_box, page
from _t1_12 import GAS, GREY, PLANT, WATER, coin, ears, house, person, purse, wave, words, works

from chb.figlib import FULL, figure

H = 2.95


@figure("t1-12-look-here-first", size=(FULL, H), kind="drawing",
        alt="In the middle stands a plant with a dotted line round it. A large blue-grey purse on the left sends one arrow to it, with the words once, when it is built. A red purse below sends a row of coins, with the words in every hour in which it runs. An arrow leaves the plant to the right, to a house and a field outside the line, and beside them is a third, grey purse with the words never signed.")
def way(c):
    page(c, FULL, H)
    works(c, 5.2, 2.75, 1.05, smoke=True)
    dotted_box(c, 4.85, 2.4, 8.75, 6.35)
    purse(c, 1.35, 5.3, 1.25, PLANT)
    arrow(c, [(2.55, 5.3), (5.0, 4.9)], "mass", width=1.8)
    words(c, 1.35, 4.05, ["once, when", "it is built"])
    purse(c, 1.35, 1.75, 0.95, GAS)
    for k in range(9):
        coin(c, 2.5 + 0.42 * k, 1.6, 0.17)
    arrow(c, [(6.25, 1.6), (6.75, 1.6), (6.75, 2.6)], "mass", colour=GAS)
    words(c, 1.35, 0.62, ["in every hour", "in which it runs"])
    arrow(c, [(8.3, 5.35), (10.6, 5.9)], "gone")
    arrow(c, [(8.3, 3.2), (10.3, 3.2)], "gone")
    house(c, 11.4, 5.15, 0.75)
    person(c, 12.4, 5.15, 0.8)
    ears(c, 10.75, 3.05, 6, 0.3, 0.55)
    c.path([(10.5, 3.05), (12.7, 3.05)], color=GREY, width=1.0)
    c.path(wave(10.5, 12.75, 2.78), color=WATER, width=2.4)
    purse(c, 11.6, 1.75, 0.95, GREY)
    words(c, 11.6, 0.62, ["who pays here", "never signed"])
    words(c, 7.0, 6.75, "the plant and its line", colour="mutedtext")
