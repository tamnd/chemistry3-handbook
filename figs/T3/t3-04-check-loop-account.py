"""T3, Chapter 4, fig:svt-check-loop. The account of one month with one number missing."""

from _t3 import GONE, MASS, ROUND, STRUT, arrow, box, page, says, words

from chb.figlib import figure


@figure("t3-04-check-loop-account", size=(5.3, 3.0), kind="drawing",
     alt="A plant as a box. 500 kg of solvent go in, of which 80 kg are bought. Out come five arrows: 420 kg come back, 10 kg into the air, 25 kg in the bottom of the still, 20 kg with the waste water, and one with a question mark.")
def account(c):
    page(c, 5.3, 3.0)
    box(c, 5.6, 3.5, 2.6, 3.6, "plant")
    arrow(c, [(2.0, 3.5), (4.3, 3.5)], "round", ROUND, 2.4)
    words(c, 1.2, 3.5, ["goes in", "500 kg"], colour=ROUND)
    arrow(c, [(1.2, 1.3), (1.2, 2.95)], "mass")
    words(c, 1.2, 0.85, "bought 80 kg", colour=MASS)
    arrow(c, [(6.0, 5.3), (6.0, 6.6), (1.2, 6.6), (1.2, 4.05)], "round", ROUND, 2.2)
    words(c, 3.6, 6.95, "comes back, 420 kg", colour=ROUND)
    for k, (name, kg) in enumerate((("into the air", 10), ("in the bottom of the still", 25), ("with the waste water", 20), ("somewhere", None))):
        y = 4.85 - 0.9 * k
        arrow(c, [(6.9, y), (8.1, y)], "gone", GONE, 1.6)
        c.text((8.3, y), STRUT + name, pos="right", gap=0)
        c.text((13.1, y), STRUT + (f"{kg} kg" if kg else "?"), pos="left", gap=0, color=GONE)
    says(c, 13.2, 0.4, "invented numbers")
