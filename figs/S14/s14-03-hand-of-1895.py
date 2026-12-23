"""S14, Chapter 3, fig:brg-hand-of-1895. One of the first X-ray pictures: the hand of Anna Bertha Ludwig."""

from chb.figlib import figure, photo


@figure("s14-03-hand-of-1895", size=(3.0, 3.6), kind="photograph",
        alt="An old X-ray picture of a hand. The bones are dark and the skin is a pale shadow around them. On one finger a dark round thing covers the bone.")
def hand(c):
    photo.show(c, photo.read("photos/roentgen-hand-1895"), width=5.7)
