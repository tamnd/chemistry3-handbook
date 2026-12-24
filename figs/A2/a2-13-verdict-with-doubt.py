"""A2, Chapter 13, fig:wrg-forms. One result in four forms, each with more of its doubt."""

from _a2_13 import A, FULL, GREY, STRUT, figure, page, tint


@figure("a2-13-verdict-with-doubt", size=(FULL, 2.45), aspect="auto", kind="story",
        alt="Four boxes, one below the other. First: the structure is A. Second: the structure is A, 99 percent. Third: the data fit A "
            "and exclude B and C. Fourth, the largest box: the same sentence, then the hand at C4 is open, and a COSY map could "
            "still break this verdict. Small labels name the four parts: fits, excluded, open, what would change it.")
def verdict_with_doubt(c):
    page(c, FULL, 2.45)
    for y, h, words, tone in ((5.7, 0.8, r"The structure is A.", GREY), (4.75, 0.8, r"The structure is A (99\,\%).", GREY), (3.8, 0.8, "The data fit A and exclude B and C.", GREY)):
        c.rounded_rect(0.7, y - h / 2, 13.3, y + h / 2, 0.08, color=tone, width=0.8, fill="white")
        c.text((1.0, y), STRUT + words, pos="right", gap=0)
    c.rounded_rect(0.7, 0.15, 13.3, 3.2, 0.08, color=A, width=1.6, fill=tint(A, 0.93))
    parts = (("fits", "The data fit A"), ("excluded", "and exclude B and C, each by its worst line."), ("open", "The hand at C4 is open."),
             ("would change it", "A COSY map could still break this verdict."))
    for k, (label, words) in enumerate(parts):
        y = 2.8 - 0.75 * k
        c.text((3.7, y), STRUT + label, pos="left", gap=0, color=A)
        c.segment((3.9, y - 0.28), (3.9, y + 0.28), color=A, width=1.2)
        c.text((4.1, y), STRUT + words, pos="right", gap=0)
    for k, y in enumerate((5.7, 4.75, 3.8, 1.68)):
        c.text((0.3, y), str(k + 1), color="mutedtext")
