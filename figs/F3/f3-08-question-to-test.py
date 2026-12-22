"""F3, Chapter 8, fig:two-question-to-test. From the question to the test."""

from _f3_08 import AIR, GAP, MADE, OTHER, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

ENDS = [
    ("one mean and", "a known value", r"$t = (\bar{x} - \mathrm{value})/u$", r"$\nu = N - 1$", AIR),
    ("two groups,", "no partners", "two scatters", r"$\nu$ by Welch", MADE),
    ("two groups,", "with partners", "take differences", r"$\nu = \mathrm{pairs} - 1$", GAP),
    ("three groups", "or more", "one test for all,", "in Chapter 11", OTHER),
]


@figure("f3-08-question-to-test", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="A box with the question, what do I compare, and four arrows to four boxes: one mean and a known value, two groups "
            "without partners, two groups with partners, and three groups or more. Under each stands the test.")
def question_to_test(c):
    f = ph.Frame(c, (0, 12), (0, 6))

    def box(x, y, w, h, colour):
        c.path([f(x - w, y - h), f(x + w, y - h), f(x + w, y + h), f(x - w, y + h)], closed=True, color=colour, width=0.9,
               fill=tint(colour, 0.85))

    box(6, 5.4, 2.1, 0.45, "#444444")
    c.text(f(6, 5.4), "What do I compare?", pos="center")
    for k, (one, two, test, free, colour) in enumerate(ENDS):
        x = 1.5 + 3 * k
        c.arrow(f(6 + (x - 6) * 0.3, 4.9), f(x, 3.92), width=0.9, color="#444444")
        box(x, 3.1, 1.32, 0.75, colour)
        c.text(f(x, 3.42), one, pos="center", color=colour)
        c.text(f(x, 2.78), two, pos="center", color=colour)
        c.segment(f(x, 2.3), f(x, 1.75), color=colour, width=0.9)
        c.text(f(x, 1.25), test, pos="center", size="footnotesize")
        c.text(f(x, 0.6), free, pos="center", size="footnotesize")
