"""Q2, Chapter 12, fig:err-opening. One line of a table before and after the repair, with its note."""
from _q2_12 import BAD, FULL, GOOD, INK, STRUT, card, figure, lines, num, page, tint


@figure("q2-12-opening-one-line-of-a-table", size=(FULL, 2.7), kind="drawing",
        alt="Two cards. The left card, before the repair, has a line of a table with the name hexafluoropropan-2-ol and the energy minus 3.76. The right card, after it, has the name hexafluoropropene and the energy plus 2.93, with an uncertainty of 0.60. Between them an old page with the three letters HFP and a question mark.")
def chart(c):
    page(c, FULL, 2.7)
    for x0, col, head, name, value, verdict in ((0.1, BAD, "before the repair", "hexafluoropropan-2-ol", num(-3.76), "the molecule would like water"),
                                                (8.86, GOOD, "after the repair", "hexafluoropropene", "$2.93 \\pm 0.60$", "it does not like water")):
        card(c, x0, 3.0, x0 + 4.5, 6.7, color=col, fill="white", width=1.2)
        lines(c, x0 + 2.25, 6.35, head, color=col)
        lines(c, x0 + 2.25, 5.5, name)
        lines(c, x0 + 2.25, 4.65, value, size="large")
        lines(c, x0 + 2.25, 3.6, verdict, color=col, size="footnotesize")
    card(c, 5.33, 3.6, 8.13, 6.4, color="#B45309", fill=tint("#B45309", 0.88))
    lines(c, 6.73, 6.05, "the old paper", color="muted", size="footnotesize")
    for y in (5.55, 4.3, 4.0):
        c.segment((5.65, y), (7.8, y), color="light", width=1.0)
    lines(c, 6.73, 4.95, "HFP ?", size="large")
    c.arrow((5.28, 4.95), (4.66, 4.95), color=BAD, width=1.4)
    c.arrow((8.18, 4.95), (8.8, 4.95), color=GOOD, width=1.4)
    card(c, 0.1, 0.25, 13.36, 2.45, color="muted", fill=tint(INK, 0.95))
    lines(c, 0.4, 2.0, "The note in the file", pos="right", color="muted", size="footnotesize")
    lines(c, 0.4, 1.45, "The entry had been given to hexafluoropropan-2-ol by mistake.", "In the old source the short name HFP stands for hexafluoropropene.", pos="right", step=0.55)
