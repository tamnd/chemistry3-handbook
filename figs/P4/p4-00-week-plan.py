"""P4, If you had it once, fig:p4-week-plan. Eight weeks as a table: the question, what to read, what to do with a pencil."""

from _p4_00 import STRUT, USED, W, page, tint

from chb.figlib import FULL, figure

ROWS = [("What is a rate a rate of?", "1.1 to 1.4", "a slope from the film of the cup"),
        ("Which shape has which order?", "2.1, 2.2", "three ladders of half-lives"),
        ("Two partners: who does what?", "2.3, 2.5", "one order, found three ways"),
        ("How sure is the constant?", "3.1 to 3.3", "one fit, and what is left over"),
        ("What does warmth do?", "5.1, 5.2, 5.4", "a barrier from two constants"),
        ("Can a law show the steps?", "4.1, 4.2, 4.5", "two lists for one law"),
        ("Who is hidden in the middle?", "6.1 to 6.4", "a law from a steady state"),
        ("What is a mechanism worth?", "15.1, 15.3, 15.5", "the six questions, once")]
HEAD = ("the question", "read", "with a pencil")
COLS = (1.35, 6.2, 8.6)
H = 0.6


@figure("p4-00-week-plan", size=(FULL, 2.2), aspect="auto", kind="map",
        alt="A table with eight rows, one for each week. 1: What is a rate a rate of? Sections 1.1 to 1.4; a slope from the film of the cup. 2: Which shape has which order? 2.1, 2.2; three ladders of half-lives. "
            "3: Two partners, who does what? 2.3, 2.5; one order, found in three ways. 4: How sure is the constant? 3.1 to 3.3; one fit and what is left over. 5: What does warmth do? 5.1, 5.2, 5.4; a barrier from two constants. "
            "6: Can a law show the steps? 4.1, 4.2, 4.5; two lists for one law. 7: Who is hidden in the middle? 6.1 to 6.4; a law from a steady state. 8: What is a mechanism worth? 15.1, 15.3, 15.5; the six questions, once.")
def week(c):
    page(c, FULL, 2.2)
    for x, t in zip(COLS, HEAD, strict=True):
        c.text((x, 5.25), STRUT + t, pos="right", size="small", color="muted", gap=0)
    for k, row in enumerate(ROWS):
        y = 4.68 - H * k
        if k % 2 == 0:
            c.polygon([(0.1, y - H / 2), (W - 0.05, y - H / 2), (W - 0.05, y + H / 2), (0.1, y + H / 2)], fill=tint(USED, 0.93), color=None)
        c.circle((0.65, y), 0.22, fill=USED, color=None)
        c.text((0.65, y), rf"\textbf{{{k + 1}}}", color="white", size="small", gap=0)
        for x, t in zip(COLS, row, strict=True):
            c.text((x, y), STRUT + t, pos="right", size="small", gap=0)
