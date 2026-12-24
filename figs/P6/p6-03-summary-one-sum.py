"""P6, Chapter 3, fig:prt-summary. One sum and the five questions that it answers."""

from _p6_03 import ENERGY, FACTOR, FULL, MANY, WAY, arrow, card, page, words

from chb.figlib import figure


@figure("p6-03-summary-one-sum", size=(FULL, 3.1), kind="map",
        alt="In the middle a round field with the sum q. Around it five questions with arrows: how many are up, how "
            "much energy, how much heat for one kelvin, how many ways, how large a push. The ways out are not "
            "written there.")
def f(c):
    page(c, FULL, 3.1)
    c.circle((6.73, 3.6), 1.15, color=FACTOR, width=1.4, fill="#E3EFEE")
    words(c, 6.73, 3.85, "one sum")
    words(c, 6.73, 3.3, "$q$", color=FACTOR)
    for (x, y), rows, color, p, q in (((2.1, 6.0), ("How many", "are up?"), WAY, (5.6, 4.3), (3.75, 5.5)),
                                      ((11.36, 6.0), ("How much", "energy?"), ENERGY, (7.86, 4.3), (9.7, 5.5)),
                                      ((2.1, 1.9), ("How large", "a push?"), WAY, (5.6, 2.9), (3.75, 2.2)),
                                      ((11.36, 1.9), ("How much heat", "for one kelvin?"), ENERGY, (7.86, 2.9), (9.7, 2.2)),
                                      ((6.73, 0.75), ("How many ways?",), MANY, (6.73, 2.35), (6.73, 1.35))):
        n = 0.62 if len(rows) == 2 else 0.45
        card(c, x - 1.6, y - n, x + 1.6, y + n, rows, color=color)
        arrow(c, p, q)
