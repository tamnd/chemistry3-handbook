"""T1, Chapter 4, Section 4. fig:rxb-nitrogen-is-the-tie. The nitrogen of the chimney tells the oxygen that came in."""

from _t1 import GREY, MASS, SUGAR, arrow, page, tint, words
from _t1_04 import COAL, TEX, flame
from _t1_numbers import flue

from chb.figlib import FULL, figure

H = 3.1
O2, CO2 = (100 * v for v in flue(0.2))
N2 = 100 - O2 - CO2
O2_IN = N2 * 21 / 79
assert (round(N2, 1), round(O2, 2), round(CO2, 2), round(O2_IN, 1), round(O2_IN - O2, 1)) == (86.6, 3.84, 9.59, 23.0, 19.2)
assert round(O2 / (O2_IN - O2), 2) == 0.20


@figure("t1-04-nitrogen-is-the-tie", size=(FULL, H), kind="drawing",
        alt="A box with a flame. A thick band of 86.6 moles of nitrogen goes straight through it from the air to the chimney. Below it 23.0 moles of oxygen come in with the nitrogen. 19.2 of them turn into the flame, and 3.84 go out. 9.59 moles of carbon dioxide leave, too.")
def way(c):
    page(c, FULL, H)
    c.path([(4.4, 0.8), (9.0, 0.8), (9.0, 7.2), (4.4, 7.2)], closed=True, color=GREY, width=1.2, fill=tint(GREY, 0.92))
    words(c, 1.0, 7.4, "the air", colour="mutedtext")
    words(c, 12.2, 7.4, "the dry gas", colour="mutedtext")
    arrow(c, [(2.9, 6.0), (10.6, 6.0)], colour=MASS, width=7.0)
    words(c, 6.7, 6.6, "the tie: nothing changes")
    words(c, 2.75, 6.0, [TEX["N2"], "86.6 mol"], pos="left")
    words(c, 10.8, 6.0, [TEX["N2"], "86.6 mol"], pos="right")
    arrow(c, [(2.9, 4.1), (10.6, 4.1)], colour=SUGAR, width=1.4)
    arrow(c, [(2.9, 4.1), (5.6, 4.1), (6.4, 3.0)], colour=SUGAR, width=2.6)
    words(c, 2.75, 4.1, [TEX["O2"], "23.0 mol"], pos="left")
    words(c, 10.8, 4.1, [TEX["O2"], "3.84 mol"], pos="right")
    words(c, 7.1, 3.35, "used: 19.2", pos="right", colour=SUGAR)
    for x in (6.1, 6.7, 7.3):
        flame(c, x, 1.2, 1.5, 0.7)
    arrow(c, [(7.9, 1.9), (10.6, 1.9)], colour=COAL, width=1.8)
    words(c, 10.8, 1.9, [TEX["CO2"], "9.59 mol"], pos="right")
    words(c, 2.9, 2.6, [r"$86.6\times\dfrac{21}{79}=23.0$"], pos="left")
