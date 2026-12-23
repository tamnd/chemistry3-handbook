"""O1, Chapter 4, fig:psh-opening. A strip with dried turmeric: plain water, soap water, and soap water with lemon on it."""

from _o1_04 import RED, YELLOW, page, strip, tint, words

from chb.figlib import FULL, figure

H = 1.75


@figure("o1-04-opening-yellow-red", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A strip of yellow paper with three wet fields. The field with plain water is yellow. The field with soap water is red. "
            "The field with soap water and then lemon juice is yellow again, with a red rim.")
def opening(c):
    page(c, FULL, H)
    at = strip(c, 0.5, 1.3, 12.9, 4.1, [(tint(YELLOW, 0.1), tint(YELLOW, 0.45)), (RED, None), (tint(YELLOW, 0.05), RED)])
    for (x, _), t in zip(at, ("water", "soap water", "soap water, then lemon"), strict=True):
        words(c, x, 0.8, t)
