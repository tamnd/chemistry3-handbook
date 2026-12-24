"""O2, Chapter 7, fig:ald-summary. One beginning and two ends: the aldol and the Claisen."""

from _o2_07 import FULL, bent, chain, figure, move, page, panel, say

H = 3.3


@figure("o2-07-summary-aldol-claisen", size=(FULL, H), aspect="auto", kind="structure",
        alt="Above, an enolate in orange and a C=O with a group X in blue: a curved arrow goes from the C=C of the enolate to the carbon atom of the C=O, the move E. Below left, X is H or a carbon group and nothing can leave: the aldol with an OH group at beta. Below right, X is OR and leaves, the move L: the Claisen with a second C=O.")
def summary(c):
    page(c, FULL, H)
    panel(c, 2.6, 4.95, 10.86, 8.3)
    _, t = chain(c, "R C(=O) X", 5.1, 6.95, 0.84, "taker")
    _, g = chain(c, "C = C(O-) R", 8.4, 6.95, 0.84, "giver")
    p, q = (g(1) + g(2)) / 2, t(2)
    bent(c, (p[0] - 0.05, p[1] + 0.16), (q[0] + 0.2, q[1] + 0.12), -0.4)
    move(c, "E", 10.4, 7.85)
    say(c, 6.73, 5.32, "the enolate attacks the poor carbon atom", "mutedtext")
    for x, text, first, last, name in ((3.35, "R C(O)(X) | C C(=O) R", "X is H or a carbon group", "nothing can leave: OH stays", "aldol"),
                                       (10.1, "R C(=O) | C C(=O) R", "X is OR", "OR leaves: a second C=O stays", "Claisen")):
        panel(c, x - 3.3, 0.05, x + 3.3, 4.1)
        c.path([(6.73 + (-1.5 if x < 5 else 1.5), 4.9), (x, 4.15)], color="ink", width=1.1, arrow="->")
        say(c, x - 3.1, 3.72, r"\textbf{" + name + "}", pos="right")
        say(c, x + 3.1 - (0.6 if x > 5 else 0), 3.72, first, "mutedtext", "left")
        chain(c, text, x, 2.15, 0.84)
        say(c, x, 0.4, last, "mutedtext")
        if x > 5:
            move(c, "L", x + 2.95, 3.7)
