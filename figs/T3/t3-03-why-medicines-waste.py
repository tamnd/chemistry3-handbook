"""T3, Chapter 3, fig:cta-why-medicines. Four reasons for a high E of medicines."""

from _t3 import GREY, MASS, box, link, page

from chb.figlib import figure


@figure("t3-03-why-medicines-waste", size=(5.3, 3.0), kind="drawing",
        alt="In the middle: much waste for each kilogram. Four boxes point to it. Many steps: each one has its own heap. High purity: each cleaning takes solvent. Small batches: one kettle for many products, washed each time. Rules and hurry: a permitted recipe is hard to change later.")
def why(c):
    page(c, 5.3, 3.0)
    mid = box(c, 6.73, 3.8, 3.4, 1.3, ["much waste for", "each kilogram"], colour=MASS, strong=True)
    for x, y, lines in ((2.4, 6.3, ["many steps:", "each has its own heap"]), (11.0, 6.3, ["high purity: each", "cleaning takes solvent"]),
                        (2.4, 1.3, ["small batches: a kettle", "is washed for each one"]), (11.0, 1.3, ["rules and hurry: a fixed", "way is hard to change"])):
        link(c, box(c, x, y, 4.4, 1.4, lines, colour=GREY), mid)
