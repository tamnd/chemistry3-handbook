"""P7, Chapter 12, fig:pou-water-has-two-lines. Between the two lines water lasts."""

from _p7 import page
from _p7_12 import O2, WATER, S, field, form, paper, say, tint, water

from chb.figlib import figure

W = 4.77


@figure("p7-12-water-has-two-lines", size=(W, 2.95), kind="graph",
        alt="Two parallel lines that fall with the pH: the upper one from 1.23 volts, the lower one from 0. Above the upper line water gives oxygen, below the lower one it gives hydrogen, "
            "and between them water lasts. The distance is 1.229 volts.")
def two(c):
    page(c, W, 2.95)
    f = paper(c, (1.5, 1.2, 11.5, 6.6))
    field(c, f, [(0, O2), (14, O2 - 14 * S), (14, -14 * S), (0, 0)], tint(WATER, 0.88))
    water(c, f)
    form(c, f(6.2, 0.33), "water lasts")
    say(c, f(9.5, 1.12), "water gives oxygen", pos="center", gap=0)
    say(c, f(4.2, -0.68), "water gives hydrogen", pos="center", gap=0)
    c.arrow(f(11, -11 * S), f(11, O2 - 11 * S), both=True, width=0.9)
    say(c, f(11.15, 0.0), "1.229 V", pos="right", gap=2)
