"""T3, Chapter 4, fig:svt-where-it-goes. A loop with 100 kg in each turn and its four doors."""

from _t3 import GONE, MASS, ROUND, arrow, box, page, says, words
from _t3_04 import LOSSES

from chb.figlib import figure


@figure("t3-04-where-it-goes", size=(5.3, 3.5), kind="drawing",
     alt="A loop of two boxes, the reaction and the still, with violet arrows between them: 100 kg go in, and 90 kg come back. Four brown arrows leave: 4 kg into the air from the reaction, 1 kg with the product, 3 kg with the waste water, and 2 kg in the bottom of the still. New solvent, 10 kg, comes in at the left.")
def where(c):
    page(c, 5.3, 3.5)
    a = box(c, 4.3, 4.6, 2.9, 1.3, ["reaction", "and washing"])
    b = box(c, 9.6, 4.6, 2.3, 1.3, "still")
    arrow(c, [(5.8, 4.6), (8.4, 4.6)], "round", ROUND, 2.0)
    words(c, 7.1, 4.95, "used", colour=ROUND)
    arrow(c, [(9.6, 5.3), (9.6, 6.75), (4.8, 6.75), (4.8, 5.3)], "round", ROUND, 2.6)
    words(c, 7.2, 7.1, "90 kg come back", colour=ROUND)
    arrow(c, [(0.4, 4.6), (2.8, 4.6)], "mass")
    words(c, 1.5, 5.15, ["new", "10 kg"], colour=MASS)
    for pts, text, at, pos in (([(3.6, 5.3), (3.6, 7.5)], ["into the air", "4 kg"], (3.4, 7.3), "left"), ([(3.4, 3.9), (3.4, 2.0)], ["with the product", "1 kg"], (3.4, 1.4), "center"),
                               ([(5.0, 3.9), (5.0, 2.7), (7.2, 2.7), (7.2, 2.0)], ["with the waste water", "3 kg"], (7.2, 1.4), "center"), ([(9.6, 3.9), (9.6, 2.0)], ["in the bottom", "of the still, 2 kg"], (10.9, 1.4), "center")):
        kg = LOSSES.get(text[0], 2)
        arrow(c, pts, "gone", GONE, 0.8 + 0.6 * kg)
        words(c, at[0], at[1], text, pos=pos, colour=GONE)
    says(c, 13.2, 0.4, "invented numbers, 100 kg in each turn")
