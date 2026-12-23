"""Q1, Chapter 5, fig:hat-turn-the-shape, the still picture of interactive/turn-the-shape: the shape of d with z squared from two sides."""

from _q1_05 import INK, MOST, axes3, page, shape, text

from chb.figlib import figure

H = 2.6


@figure("q1-05-turn-the-shape", size=(MOST, H), kind="orbital",
        alt="The shape of d with z squared, two times. Left from the side: two long blue leaves up and down and an orange ring around the middle. Right from far above: the upper leaf comes toward you, and the ring is a "
            "wide round belt around it.")
def two_sides(c):
    page(c, MOST, H)
    for x, view, words in ((3.1, (25, 14), "from the side"), (9.1, (25, 58), "from above")):
        hidden = shape(c, (x, 3.6), 1.15, "dz2", view=view, n=190)
        axes3(c, (x, 3.6), 1.15, 2.45, view=view, hidden=hidden)
        text(c, x, 0.35, words, INK)
