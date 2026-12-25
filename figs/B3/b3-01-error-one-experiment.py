"""B3, Chapter 1, fig:tfp-error. The short story and the longer one. The stations are those of the text."""

from _b3 import RIGHT, WRONG, page
from _b3_01 import lines, words
from _b3_ideas import box, link
from chb.figlib import FULL, figure

STEPS = (("1944", ["enzymes ask"], ["one percent", "of protein?"]), ("1949", ["at most 0.02 percent", "of protein"], ["can it be so", "in a virus?"]),
         ("1952", ["the thread goes in"], ["a quarter of the", "coats stayed"]), ("1953", ["the shape shows", "how to copy"], ["is it so in", "all life?"]))


@figure("b3-01-error-one-experiment", size=(FULL, 2.95), aspect="auto", kind="story",
        alt="Above, a red box: one experiment proved it. Below, four green boxes in a row for 1944, 1949, 1952 and 1953, and under each of them the doubt that it left. An arrow goes from each doubt to the next box.")
def error_one_experiment(c):
    page(c, FULL, 2.95)
    words(c, 0.2, 7.05, "the short story", "right", WRONG)
    a = box(c, 3.6, 6.15, 4.2, 0.85, "one experiment", WRONG)
    b = box(c, 9.9, 6.15, 4.9, 0.85, "everybody knows: DNA", WRONG)
    link(c, a, b, colour=WRONG)
    words(c, 0.2, 4.95, "the longer story", "right", RIGHT)
    last = None
    for k, (year, what, doubt) in enumerate(STEPS):
        x = 1.78 + 3.36 * k
        words(c, x, 4.4, year)
        box(c, x, 3.45, 3.15, 1.15, what, RIGHT, strong=True)
        c.path([(x - 1.35, 0.35), (x + 1.35, 0.35), (x + 1.35, 1.6), (x - 1.35, 1.6)], closed=True, fill="#F8FAFC", color="#6B7280", width=0.8, dash="dashed")
        lines(c, x, 1.18, doubt, colour="mutedtext")
        c.arrow((x, 2.82), (x, 1.68), color="#6B7280", width=0.9)
        if last is not None:
            c.arrow((last + 1.4, 1.3), (x - 1.0, 2.82), color=RIGHT, width=1.1)
        last = x
