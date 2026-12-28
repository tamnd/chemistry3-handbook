"""T3, Chapter 1, fig:www-summary-one-question-earlier. Five stations and the arrow back to the first."""

from itertools import pairwise

from _t3 import GREY, MASS, RIGHT, ROUND, WRONG, arrow, box, link, page, words
from chb.figlib import FULL, figure


@figure("t3-01-summary-one-question-earlier", size=(FULL, 2.6), kind="drawing",
        alt="Five boxes in a row: use, reach, harm, proof, rule, with the word years between them. A violet arrow with a double "
            "head goes from the last box over the top back to the first, with the words and then, asked at the start. "
            "Below, a brace from use to harm says delay in the ground, and a brace from harm to rule says delay in the mind.")
def views(c):
    page(c, FULL, 2.6)
    b = []
    for i, t in enumerate(("use", "reach", "harm", "proof", "rule")):
        b.append(box(c, 1.45 + 2.65 * i, 2.6, 1.55, 1.1, t, (MASS, MASS, WRONG, GREY, RIGHT)[i], strong=True))
    for p, q in pairwise(b):
        link(c, p, q)
        words(c, (p[0] + q[0]) / 2, 2.0, "years", colour=GREY, size="footnotesize")
    arrow(c, [(12.05, 3.2), (12.05, 4.5), (1.45, 4.5), (1.45, 3.2)], "round", width=1.6)
    words(c, 6.75, 4.95, "ask ``and then?'' here, before the first use", colour=ROUND)
    c.brace((6.75, 1.65), (1.45, 1.65), "")
    c.brace((12.05, 1.65), (6.85, 1.65), "")
    words(c, 4.1, 1.0, "delay in the ground")
    words(c, 9.45, 1.0, "delay in the mind")
