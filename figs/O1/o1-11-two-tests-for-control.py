"""O1, Chapter 11, fig:cjg-two-tests. Two tests that show whether the hills or the valleys decide."""

from _o1_11 import page, words
from _o1_ideas import INKS, box, link

from chb.figlib import FULL, figure

H = 3.0


@figure("o1-11-two-tests-for-control", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Two rows of boxes. Test 1: look early and look late. The same ratio means that nothing goes back or that all is at rest, another ratio means that there is a way back. "
            "Test 2: put the pure near product back. It stays, or it turns into the mixture.")
def tests(c):
    page(c, FULL, H)
    for y, title, first, second, no, yes, closed in (
            (5.55, "Test 1", ["look early:", "what is the ratio?"], ["look late:", "and now?"], "the same", "another one",
             ["no way back, or", "all is at rest already"]),
            (2.0, "Test 2", ["take the pure", "near product"], ["put it back into", "the same flask"], "it stays", "it changes",
             ["no way back:", "the hills decide"])):
        words(c, 0.25, y + 1.1, title, "accent", "right")
        a = box(c, 1.85, y, 3.2, 1.15, first)
        b = box(c, 6.0, y, 3.2, 1.15, second)
        up = box(c, 11.35, y + 0.85, 3.9, 1.15, closed, INKS[2])
        low = box(c, 11.35, y - 0.85, 3.9, 1.15, ["a way back:", "the valleys decide"], INKS[1])
        link(c, a, b)
        link(c, b, up)
        link(c, b, low)
        words(c, 8.45, y + 0.78, no, INKS[2])
        words(c, 8.45, y - 0.78, yes, INKS[1])
