"""Q2, Chapter 9, fig:spr-loop. The loop of a run: places, pushes, new places, new speeds."""

from _q2_09 import FIELD, FULL, GREY, arrow, card, page, words

from chb.figlib import figure


@figure("q2-09-loop-of-a-run", size=(FULL, 2.6), kind="drawing",
        alt="Four boxes in a ring with arrows. Places, then the pushes that follow from them, then new places after a short time, then new "
            "speeds from the mean of the old and the new push, and back to the start. In the middle stand the words again, a few "
            "thousand times.")
def fig(c):
    page(c, FULL, 2.6)
    card(c, 0.6, 4.3, 5.0, 5.9, ["places and speeds", "of all balls"], color=GREY)
    card(c, 8.6, 4.3, 13.0, 5.9, ["pushes", "from all near pairs"], color=FIELD)
    card(c, 8.6, 0.7, 13.0, 2.3, ["new places", "a short time later"], color=GREY)
    card(c, 0.6, 0.7, 5.0, 2.3, ["new pushes, then speeds", "with the mean push"], color=FIELD)
    arrow(c, (5.2, 5.1), (8.4, 5.1), width=1.6)
    arrow(c, (10.8, 4.1), (10.8, 2.5), width=1.6)
    arrow(c, (8.4, 1.5), (5.2, 1.5), width=1.6)
    arrow(c, (2.8, 2.5), (2.8, 4.1), width=1.6)
    words(c, 6.8, 3.5, "again and again:")
    words(c, 6.8, 3.0, "one turn is one step")
