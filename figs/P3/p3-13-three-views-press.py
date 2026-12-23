"""P3, Chapter 13, fig:sqz-three-views-press. The reaction in the steel, among the molecules and in symbols."""

from _p3_13 import GOLD, LEAF, gauge, page, words

from chb.figlib import FULL, figure
from chb.figlib import particles as pt

COLOURS = "real"


@figure("p3-13-three-views-press", size=(FULL, 2.7), kind="three-views",
        alt="Three panels. You see a closed tube of steel with a gauge at 100 atmospheres. The molecules: one of nitrogen and "
            "three of hydrogen become two of ammonia, and back again. The symbols: the pressure of ammonia squared over the "
            "pressure of nitrogen times that of hydrogen cubed is K.")
def three_views_press(c):
    page(c, FULL, 2.7)
    for x, t in ((2.0, "You see"), (6.7, "The molecules"), (11.3, "The symbols")):
        words(c, (x, 6.4), t, color="mutedtext")
    for x in (4.0, 9.35):
        c.segment((x, 0.4), (x, 6.2), color="light", width=0.8)
    c.rounded_rect(0.6, 1.6, 3.4, 3.3, 0.35, color="#4B5563", width=1.2, fill="#B4BBC4")
    c.segment((2.0, 3.3), (2.0, 4.0), color="#4B5563", width=3.0)
    gauge(c, 2.0, 4.65, 0.68, 0.5)
    words(c, (2.0, 0.95), "450 °C, 100 atm")
    pt.molecule(c, (4.85, 4.4), "N2", r=0.3, show="none")
    for k in range(3):
        pt.molecule(c, (4.7 + 0.12 * (k % 2), 3.3 - 0.75 * k), "H2", r=0.3, show="none")
    for y in (4.0, 2.4):
        pt.molecule(c, (8.4, y), "NH3", r=0.3, show="none")
    c.arrow((5.75, 3.35), (7.45, 3.35), color=LEAF, width=1.5)
    c.arrow((7.45, 2.85), (5.75, 2.85), color=GOLD, width=1.5)
    words(c, (6.7, 0.95), "four become two, and back")
    c.text((11.35, 4.2), "$\\dfrac{p(\\mathrm{NH_3})^2\\,(p^\\circ)^2}{p(\\mathrm{N_2})\\,p(\\mathrm{H_2})^3}$")
    c.text((11.35, 2.5), "$=\\,K$", color=LEAF)
    words(c, (11.35, 0.95), "one quotient")
