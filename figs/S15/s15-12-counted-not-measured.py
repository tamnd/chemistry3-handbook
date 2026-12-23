"""S15, Chapter 12, fig:sig-counted-not-measured. Counted numbers and measured numbers."""

from _s15 import GREY, STRUT, coin, open_cup, page, pocket_scale, spoon
from _s15_12 import SAID, card

from chb.figlib import FULL, figure


@figure("s15-12-counted-not-measured", size=(FULL, 1.7), kind="drawing",
        alt=("Left, counted: twenty coins, and the formula H2O with two atoms of hydrogen in each molecule, both exact. Right, measured: a "
             "pocket scale with 5.0 g and a glass with about 110 mL of water, both with a doubt."))
def draw(c):
    page(c, FULL, 1.7)
    card(c, 0.2, 0.15, 6.45, 4.15, GREY)
    card(c, 7.0, 0.15, 13.25, 4.15, SAID)
    c.text((3.3, 3.75), STRUT + "counted: no doubt")
    c.text((10.1, 3.75), STRUT + "measured: a doubt")
    for k in range(20):
        coin(c, 0.75 + 0.56 * (k % 10), 2.9 - 0.62 * (k // 10), 0.24)
    c.text((3.3, 1.72), STRUT + "20 coins")
    c.label((3.3, 1.1), r"\mathrm{H_2O}", pos="center", size="large")
    c.text((3.3, 0.5), STRUT + "2 atoms of H in each molecule")
    pocket_scale(c, 8.75, 1.3, "5.0 g")
    spoon(c, 8.6, 2.35, w=1.7)
    c.text((8.75, 0.5), STRUT + "5.0 g of soda")
    open_cup(c, 11.7, 1.3, w=1.7, h=1.7, level=0.55)
    c.text((11.7, 0.5), STRUT + "about 110 mL")
