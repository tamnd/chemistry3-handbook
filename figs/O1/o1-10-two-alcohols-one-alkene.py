"""O1, Chapter 10, fig:alk-two-alcohols. 1-Methylcyclopentene by the way of the acid and by the way of borane."""

from _o1_10 import GREY, HIGH, LOW, mid, page, words

from chb.figlib import FULL, figure

H = 2.6


@figure("o1-10-two-alcohols-one-alkene", size=(FULL, H), kind="structure",
        alt="1-Methylcyclopentene at the left. The upper arrow, water with acid, leads to 1-methylcyclopentan-1-ol, with OH and CH3 on one carbon atom. The lower arrow, borane and then "
            "peroxide, leads to trans-2-methylcyclopentan-1-ol, with OH and CH3 on neighbouring carbon atoms, one on a wedge and one on dashes.")
def two(c):
    page(c, FULL, H)
    mid(c, "1-methylcyclopentene", 1.3, 3.3, bond=0.72)
    words(c, 1.5, 1.95, "one alkene", GREY)
    for y, colour, lines, record, name in ((5.0, LOW, "water, acid", "1-methylcyclopentan-1-ol", "1-methylcyclopentan-1-ol"),
                                           (1.75, HIGH, "borane, then peroxide", "2-methylcyclopentan-1-ol-1s2s", r"\textit{trans}-2-methylcyclopentan-1-ol")):
        c.path([(3.0, 3.3 + (0.35 if y > 3 else -0.35)), (4.3, y), (7.4, y)], color=colour, width=1.0, arrow="->")
        words(c, 5.85, y + 0.33, lines, colour)
        mid(c, record, 9.3, y + 0.1, bond=0.72)
        words(c, 10.4, y - 1.35, name)
