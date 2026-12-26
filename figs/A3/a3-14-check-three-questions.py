"""A3, Chapter 14: check three questions."""

from _a3_14 import INK, METAL, lines, page, tint, words
from chb.figlib import FULL, figure


@figure("a3-14-check-three-questions", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="A plan for the tea in the middle: one cup, a small part, a filter, a liquid column, a line of standards. Four bubbles "
            "around it. A: Which colour has the machine? B: What would she do if it were twice as much? C: How do you know that "
            "your standard is right? D: How do you measure the volume of the cup?")
def check_three_questions(c):
    page(c, FULL, 2.5)
    c.rounded_rect(5.0, 0.5, 8.45, 5.85, 0.12, color=INK, width=1.2, fill="white")
    words(c, 6.72, 5.4, "Plan: the tea")
    c.segment((5.2, 5.05), (8.25, 5.05), color=METAL, width=0.8)
    lines(c, 5.25, 4.6, ["1 cup, its volume", "a small part", "a filter", "a liquid column", "a line of standards", "± 2.6 %, wanted 10 %"], pos="right", down=0.68)
    for t, a, b, y, tip, rows in (("A", 0.2, 4.2, 3.7, (5.0, 4.1), ["Which colour has", "the machine?"]), ("B", 9.25, 13.25, 3.7, (8.45, 4.1), ["What would she do", "if it were", "twice as much?"]),
                                  ("C", 0.2, 4.2, 0.7, (5.0, 1.9), ["How do you know", "that your standard", "is right?"]), ("D", 9.25, 13.25, 0.7, (8.45, 1.9), ["How do you measure", "the volume of", "the cup?"])):
        c.rounded_rect(a, y, b, y + 2.1, 0.18, color="#86198F", width=1.0, fill=tint("#86198F", 0.93))
        e = b if a < 5 else a
        c.path([(e, y + 1.25), tip, (e, y + 0.9)], color="#86198F", width=1.0, fill=tint("#86198F", 0.93))
        words(c, a + 0.35, y + 1.75, t, "#86198F")
        lines(c, (a + b) / 2 + 0.1, y + 1.05 + 0.21 * (len(rows) - 1), rows)
