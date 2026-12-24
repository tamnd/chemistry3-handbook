"""P7, Chapter 5, fig:nst-summary-map. The chapter in one picture."""

from _p7 import page
from _p7_ideas import box, link

from chb.figlib import FULL, figure


@figure("p7-05-summary-map", size=(FULL, 2.45), kind="map",
        alt="A map. From one border at rest an arrow goes to the law of Nernst with 59 millivolts for a factor of ten. The ion cloud joins from above. From the law arrows go to five boxes: the "
            "voltage of a cell, the standard potential, the activity coefficient, the solubility of a salt, and the formal potential. The first four have thick frames.")
def summary(c):
    page(c, FULL, 2.45)
    rest = box(c, 1.95, 5.0, 3.3, 1.15, ["one border at rest:", "two equal sums"])
    law = box(c, 6.73, 5.0, 3.9, 1.15, ["the law of Nernst:", "59 mV for a factor of ten"])
    cloud = box(c, 11.5, 5.0, 3.3, 1.15, ["the ion cloud:", "what an ion counts"])
    link(c, rest, law)
    link(c, cloud, law)
    ends = (("the voltage", "of a cell", True), ("the standard", "potential", True), ("the activity", "coefficient", True), ("how much salt", "dissolves", True), ("the formal", "potential", False))
    c.segment((6.73, 4.42), (6.73, 2.9), width=0.9)
    c.segment((1.37, 2.9), (12.09, 2.9), width=0.9)
    for k, (one, two, strong) in enumerate(ends):
        x = 1.37 + 2.68 * k
        box(c, x, 1.35, 2.4, 1.15, [one, two], strong=strong)
        c.arrow((x, 2.9), (x, 1.98), width=0.9)
