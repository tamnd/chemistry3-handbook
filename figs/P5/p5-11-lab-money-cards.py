"""P5, Chapter 11, fig:pes-lab-cards. One card, its sum, and its cross on the scale."""

from _p5 import GREY, LOST, STRUT, cross, page
from _p5_11 import Axis

from chb.figlib import FULL, figure


@figure("p5-11-lab-money-cards", size=(FULL, 1.9), kind="drawing",
        alt="A paper card with the number 5.37. An arrow leads to the sum 21.22 minus 5.37 is 15.85. A second arrow leads to a scale from 15 to 20 with a cross at 15.85.")
def cards(c):
    page(c, FULL, 1.9)
    c.rounded_rect(0.75, 2.6, 3.05, 4.2, 0.1, color="light", width=0.8, fill="white")
    c.rounded_rect(0.5, 2.75, 2.8, 4.35, 0.1, color=GREY, width=1.0, fill="#FDF6E3")
    c.text((1.65, 3.55), STRUT + "5.37", size="large")
    c.arrow((3.35, 3.55), (4.4, 3.55), width=1.2)
    c.text((6.6, 3.55), r"$21.22 - 5.37 = 15.85$")
    c.text((1.65, 4.6), STRUT + "motion", color="mutedtext")
    c.text((6.6, 4.3), STRUT + "photon less motion is price", color="mutedtext")
    ax = Axis(c, 0.9, 12.4, 1.2, 15, 20, range(15, 21), 0, "price in eV")
    cross(c, ax(15.85), 1.45, 0.13, colour=LOST, width=1.8)
    c.path([(6.6, 3.2), (6.6, 2.1), (ax(15.85) + 0.3, 2.1)], width=1.2)
    c.arrow((ax(15.85) + 0.3, 2.1), (ax(15.85) + 0.05, 1.7), width=1.2)
