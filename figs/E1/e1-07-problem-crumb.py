"""E1, Chapter 7, fig:bak-problem-crumb. A photograph of the crumb of a bread, by Steph."""

from _e1_07 import page

from chb.figlib import WIDE, figure, photo

H = 2.72


@figure("e1-07-problem-crumb", size=(WIDE, H), kind="photograph",
        alt="Photograph of the cut face of a loaf. The crumb is full of small holes of many sizes, most of them round and some long, and the crust above it is brown.")
def problem_crumb(c):
    page(c, WIDE, H)
    photo.show(c, photo.read("photos/loaf-crumb"), 9.8, at=(0.5, 6.7))
