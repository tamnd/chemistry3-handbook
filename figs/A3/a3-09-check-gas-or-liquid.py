"""A3, Chapter 9, fig:clm-check-gas. Four jobs with an empty box each."""

from _a3_09 import GREY, box, lines, page, words
from chb.figlib import FULL, figure

H = 2.4


@figure("a3-09-check-gas-or-liquid", size=(FULL, H), kind="drawing",
        alt="Four cards with an empty box under each: how much sugar is in a juice, which scents are in the peel of an orange, how much caffeine is "
            "in a cold tea, and how much table salt is in a soup.")
def draw(c):
    page(c, FULL, H)
    jobs = (["How much sugar", "is in a juice?"], ["Which scents are", "in an orange peel?"], ["How much caffeine", "is in a cold tea?"], ["How much salt", "is in a soup?"])
    for k, t in enumerate(jobs):
        x = 0.2 + 3.32 * k
        box(c, x, 0.3, x + 3.1, 5.8, GREY, 0.94)
        words(c, x + 0.35, 5.25, str(k + 1), "mutedtext")
        lines(c, x + 1.55, 4.3, t)
        box(c, x + 0.45, 1.5, x + 2.65, 2.7, "ink", None, 1.0)
        words(c, x + 1.55, 2.1, "?", "mutedtext")
        words(c, x + 1.55, 0.9, "gas or liquid", "mutedtext")
