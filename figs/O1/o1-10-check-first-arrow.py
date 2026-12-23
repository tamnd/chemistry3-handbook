"""O1, Chapter 10, fig:alk-check-first-arrow. Three meetings, from the records of the steps, without their arrows."""

from _o1_10 import GREY, page, state, step, words

from chb.figlib import FULL, figure

H = 1.75
LINES = [("propene-and-hydrogen-bromide", (1, 2, 3)), ("ethene-and-bromine", (1, 2)), ("ethene-and-oxonium", (1, 2))]


@figure("o1-10-check-first-arrow", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Three pairs of molecules without arrows. A: propene under hydrogen bromide. B: ethene under bromine. C: ethene under an oxonium ion.")
def check(c):
    page(c, FULL, H)
    for x, letter, (name, show) in zip((0.55, 5.55, 9.0), "ABC", LINES, strict=True):
        words(c, x, 4.05, letter, GREY)
        state(c, step(name), 1, x + 0.1, 2.0, bond=1.05, letters=show, arrows=False)
