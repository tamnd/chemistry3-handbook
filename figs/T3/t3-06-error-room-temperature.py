"""T3, Chapter 6, fig:nrj-error-room-temperature. What the paper reports and what one kilogram takes."""

from _t3 import ENERGY, WATER, page, words
from _t3_06 import dry, rect, stir
from chb.figlib import FULL, figure


@figure("t3-06-error-room-temperature", size=(FULL, 2.6), kind="drawing",
        alt="Left a place for a bar with the word heating and the number 0. Right two bars: 8.6 megajoules for the stirrer and, far"
            " higher, 127 for the drying.")
def views(c):
    page(c, FULL, 2.6)
    c.segment((0.8, 1.6), (4.8, 1.6), color="ink", width=1.1)
    c.segment((6.6, 1.6), (12.8, 1.6), color="ink", width=1.1)
    c.segment((2.0, 1.62), (3.6, 1.62), color=ENERGY, width=2.4)
    words(c, 2.8, 2.0, "0")
    words(c, 2.8, 1.15, "heating")
    words(c, 2.8, 6.1, ["what the paper reports,", "in MJ"], line=0.45)
    for x, mj, ink, t, n in ((8.1, stir(48, 0.02), WATER, "stir", "8.6"), (11.2, dry(0.02), ENERGY, "dry", "127")):
        rect(c, x - 0.8, 1.6, x + 0.8, 1.6 + mj * 0.03, ink, ink, 0.45, 0.7)
        words(c, x, 1.6 + mj * 0.03 + 0.3, n)
        words(c, x, 1.15, t)
    words(c, 8.1, 6.1, ["what 1 kg takes,", "in MJ"], line=0.45)
