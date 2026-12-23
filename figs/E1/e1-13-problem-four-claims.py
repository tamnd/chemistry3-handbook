"""E1, Chapter 13, the figure of exr:cla-four-claims. Four fronts with one claim each."""

from _e1 import page
from _e1_13 import BACK_SIDE, CAN, FRONT, PLUM, front

from chb.figlib import FULL, figure


@figure("e1-13-problem-four-claims", size=(FULL, 1.95), kind="drawing",
        alt="Four packs. A soap says with 5 percent olive oil. A cream says for a new you. A toothpaste says 9 of 10 users are happy. A shower gel says free from "
            "gluten.")
def claims(c):
    page(c, FULL, 1.95)
    for k, (name, words, colour, kind) in enumerate((("A: soap", (r"with 5\,\% ", "olive oil"), FRONT, "box"), ("B: cream", ("for a", "new you"), PLUM, "tube"),
                                                     ("C: toothpaste", ("9 of 10 users", "are happy"), BACK_SIDE, "box"),
                                                     ("D: shower gel", ("free from", "gluten"), CAN, "bottle"))):
        front(c, 0.35 + 3.25 * k, 0.65, 2.95, 3.6, name, words, colour, kind)
