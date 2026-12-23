"""E1, Chapter 9, fig:scl-bleach-alone. One bottle on its own shelf, and three reasons."""

from _e1 import page
from _e1_09 import BAD, IRON
from _e1_09b import bottle
from _e1_ideas import box

from chb.figlib import FULL, figure


@figure("e1-09-bleach-alone", size=(FULL, 2.3), kind="drawing",
        alt="One closed bottle of bleach on a shelf of its own. Three reasons stand beside it: with an acid it gives chlorine, with ammonia it gives "
            "chloramines, and the label of another cleaner may hide one of the two.")
def alone(c):
    page(c, FULL, 2.3)
    c.path([(0.2, 5.5), (0.2, 0.6), (4.2, 0.6), (4.2, 5.5)], color=IRON, width=2.4)
    bottle(c, 1.3, 0.68, 1.8, 3.6, BAD, "bleach", lock=True)
    c.text((2.2, 4.95), "alone")
    for k, words in enumerate((["with an acid:", "chlorine, a poisonous gas"], ["with ammonia:", "chloramines, poisonous gases"],
                               ["with any other cleaner: its label may name", "an acid or ammonia by a word you do not know"])):
        y = 4.9 - 1.85 * k
        box(c, 9.2, y, 8.0, 1.15, words, BAD)
        c.arrow((4.4, 2.6 + 0.6 * (1 - k)), (5.1, y), color="muted", width=0.9)
