"""Q2, Chapter 9, fig:spr-learning. Four stations of a force field that learns. The still picture of the moving one."""

from _q2_09 import FIELD, FULL, GREY, HYBRID, XTB, arrow, card, page, words

from chb.figlib import figure


@figure("q2-09-field-from-learning", size=(FULL, 2.6), kind="drawing",
        alt="Four boxes with arrows. One: many small shapes, each computed with electrons. Two: a function with many thousand numbers is matched to them. Three: "
            "the function moves the balls of a run. Four: is the new shape like the old ones? If yes, go on with the run. If no, compute it with electrons and go back to one.")
def fig(c):
    page(c, FULL, 2.6)
    card(c, 0.3, 3.9, 4.2, 5.9, ["1  compute", "many small shapes", "with electrons"], color=HYBRID)
    card(c, 4.9, 3.9, 8.8, 5.9, ["2  match", "a function with", "many thousand numbers"], color=XTB)
    card(c, 9.5, 3.9, 13.4, 5.9, ["3  move", "the balls with", "this function"], color=FIELD)
    card(c, 7.2, 0.6, 13.4, 2.4, ["4  ask at each step:", "is this shape like those of box 1?"], color=GREY)
    arrow(c, (4.25, 4.9), (4.85, 4.9), width=1.5), arrow(c, (8.85, 4.9), (9.45, 4.9), width=1.5)
    arrow(c, (12.0, 3.8), (12.0, 2.5), width=1.5), arrow(c, (10.6, 2.5), (10.6, 3.8), width=1.5)
    words(c, 10.4, 3.15, "yes", pos="left")
    c.path([(7.1, 1.5), (2.2, 1.5), (2.2, 3.3)], width=1.5)
    arrow(c, (2.2, 3.2), (2.2, 3.8), width=1.5)
    words(c, 4.6, 1.85, "no: compute it first")
