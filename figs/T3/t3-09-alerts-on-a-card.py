"""T3, Chapter 9, fig:dlt-alerts-on-a-card. Four cards, each a general shape with the word "ask", so a warning is shown without
naming a real group or any harm."""

from _t3 import page, words
from _t3_09 import alert_card
from chb.figlib import figure


@figure("t3-09-alerts-on-a-card", size=(5.3, 2.4), kind="drawing",
        alt="Four small cards in a row. Each holds a plain, made-up shape and the word ask below it: a ring, a three-way branch, a "
            "pair of parallel lines, and a short tail of three dots. None is a real chemical group; each only says ask.")
def alerts(c):
    page(c, 5.3, 2.4)
    shapes = ["ring", "branch", "double", "tail"]
    xs = [2.4, 5.4, 8.4, 11.4]
    for x, s in zip(xs, shapes):
        alert_card(c, x, 3.1, s)
    words(c, 13.46 / 2, 0.55, "general shapes, not real groups: each card asks, none accuses", colour="ink", size="small")
