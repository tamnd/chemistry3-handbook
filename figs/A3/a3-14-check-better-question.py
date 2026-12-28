"""A3, Chapter 14: check better question."""

from _a3_14 import bubble, lines, page, person
from chb.figlib import FULL, figure


@figure("a3-14-check-better-question", size=(FULL, 2.0), aspect="auto", kind="drawing",
        alt="Three people. The first asks: Is the water good? The second asks: how much nitrate is in the water of my well today, "
            "with an error of 5 milligrams per litre? The third asks: What is in this water? I want all of it.")
def check_better_question(c):
    page(c, FULL, 2.0)
    for x, a, b, rows, colour in ((1.9, 0.15, 3.65, ["Is the water", "good?"], "#0F6868"),
                                  (6.7, 3.95, 9.45, ["How many mg/L of nitrate", "are in the water of my well", "today, ± 5 mg/L?"], "#B45309"),
                                  (11.5, 9.75, 13.3, ["What is in", "this water? I want", "all that is in it."], "#86198F")):
        person(c, x, 0.2, colour, 1.0)
        bubble(c, a, 2.9, b, 4.75, (x, 2.1), colour)
        lines(c, (a + b) / 2, 3.83 + 0.21 * (len(rows) - 1), rows)
