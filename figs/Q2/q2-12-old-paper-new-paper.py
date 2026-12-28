"""Q2, Chapter 12, fig:err-old-new. The way of a number from an old paper into a table."""
from _q2_12 import BAD, FULL, GOOD, INK, STRUT, box, card, figure, lines, num, page


@figure("q2-12-old-paper-new-paper", size=(FULL, 2.9), kind="drawing",
        alt="Four boxes in a row with arrows: an old paper with the short name HFP, a review with the name hexafluoropropan-2-ol and minus 3.76, a table for programs with the same line, and the file of today with hexafluoropropene and 2.93. A branch below: the paper on the repair writes 2.31, and the file has 2.31 as the computed value.")
def chart(c):
    page(c, FULL, 2.9)
    row = (("the old source", ("HFP", ""), INK), ("a list", ("hexafluoro-", "propan-2-ol", num(-3.76)), BAD), ("the table", ("copied:", num(-3.76)), BAD), ("version 0.52", ("hexafluoro-", "propene", num(2.93)), GOOD))
    for i, (head, words, col) in enumerate(row):
        x = 0.1 + 3.5 * i
        lines(c, x + 1.38, 7.0, head, color="muted")
        box(c, x, 4.4, x + 2.76, 6.5, *[w for w in words if w], color=col, step=0.55)
        if i:
            c.arrow((x - 0.68, 5.45), (x - 0.06, 5.45), color="ink", width=1.4)
    lines(c, 3.2, 3.75, "the short name", "is read wrongly", color=BAD, size="footnotesize")
    lines(c, 10.2, 3.75, "somebody opens", "the old source", color=GOOD, size="footnotesize")
    card(c, 2.2, 0.25, 11.26, 2.65, color="muted", dash="dashed")
    lines(c, 6.73, 2.2, "still open: the energy after the repair, in kcal/mol", color="muted")
    lines(c, 4.5, 1.45, "the paper on the repair", "2.31", step=0.6)
    lines(c, 8.96, 1.45, "the file, measured", "2.93 (2.31 is computed)", step=0.6)
    c.text((6.73, 0.85), r"$\neq$", gap=0)
