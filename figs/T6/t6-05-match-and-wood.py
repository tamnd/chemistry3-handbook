"""T6, Chapter 5, fig:hys-match-and-wood. Five matches, one new and four burned. The picture is a photograph, and the words stand beside it."""

from _t6 import page, words

from chb.figlib import FULL, figure

COLOURS = "real"
from chb.figlib import photo


@figure("t6-05-match-and-wood", size=(FULL, 2.35), kind="photograph",
        alt="A photograph of five wooden matches side by side on a red-brown table. The left match is new, with a brown head. The "
            "next four have black heads, and the black part of the wood gets longer from left to right. The last two are bent.")
def views(c):
    page(c, FULL, 2.35)
    photo.show(c, photo.read("photos/new-match-and-burnt"), 8.4, (0.1, 5.87), credit=False)
    words(c, 8.9, 4.8, ["Left: never lit.", "It can wait for years."], pos="right", gap=0)
    words(c, 8.9, 3.0, ["The other four:", "lit once."], pos="right", gap=0)
    words(c, 8.9, 1.2, ["All five lie", "in the same air."], pos="right", colour="mutedtext", gap=0)
