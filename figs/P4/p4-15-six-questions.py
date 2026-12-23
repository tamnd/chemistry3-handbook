"""P4, Chapter 15, fig:clo-six. The page to keep: six questions for every rate law."""

from _p4_15 import FORMED, FULL, HIDDEN, NEW, USED, card, page, tint

from chb.figlib import figure


@figure("p4-15-six-questions",
        size=(FULL, 3.1),
        aspect="auto",
        kind="drawing",
        alt="A page with six numbered questions. 1: what do I see, and of what is it the amount? 2: how does it fall, over most of "
        "its way? 3: what does each partner do, if I change only this one? 4: which lists of steps give this law? At least two."
        " 5: what else must the list pass: warmth, light, a product, a borrowed constant? 6: in which run do the lists that are"
        " left differ most?")
def six_questions(c):
    page(c, FULL, 3.1)
    card(c, 0.2, 0.15, 13.26, 7.7, "muted", tint("ink", 0.98), width=0.9)
    rows = (
        ("What do I see,", "and of what is it the amount?", USED),
        ("How does it fall,", "over most of its way?", USED),
        ("What does each partner do,", "if I change only this one?", USED),
        ("Which lists of steps give this law?", "Write down at least two.", HIDDEN),
        ("What else must the list pass?", "Warmth, light, a product, a borrowed constant.", FORMED),
        ("In which run do the lists differ most?", "Compute $g$. Above 4: go and do it.", NEW),
    )
    for i, (a, b, col) in enumerate(rows):
        y = 7.0 - 1.23 * i
        c.circle((0.95, y - 0.02), 0.36, width=1.0, color=col, fill=tint(col, 0.85))
        c.text((0.95, y - 0.02), str(i + 1), pos="center", color=col)
        c.text((1.65, y + 0.24), a, pos="right", gap=0, color=col)
        c.text((1.65, y - 0.28), b, pos="right", gap=0)
        c.segment((9.9, y - 0.35), (12.9, y - 0.35), color="muted", width=0.5)
    c.text((11.4, 7.25), "your answers", pos="center", color="muted")
