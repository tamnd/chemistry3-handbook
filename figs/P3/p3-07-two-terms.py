"""P3, Chapter 7, fig:pot-two-terms. The two parts of the price of sodium on the way out of a cell."""

from _p3 import page
from _p3_07 import FAR, GIBBS, RT37, STOCK, log_mu, tint, words

from chb.figlib import BACK, FULL, figure

COLOURS = "real"
RATIO = log_mu(145 / 12, RT37)
VOLT = FAR * 0.070 / 1000
assert (round(RATIO, 1), round(VOLT, 1), round(RATIO + VOLT, 1)) == (6.4, 6.8, 13.2)


@figure("p3-07-two-terms", size=(FULL, 2.6), kind="energy-profile",
        alt="Steps of an energy from the inside of a cell to the outside. From the level of sodium inside, a bar goes up by 6.4 "
            "kJ/mol for the concentration, 12 to 145 mmol/L. On it stands a bar of 6.8 for the voltage, 70 mV. The level outside is 13.2 kJ/mol higher.")
def two(c):
    page(c, FULL, 2.6)
    y0, k = 0.9, 0.36
    y1, y2 = y0 + k * RATIO, y0 + k * (RATIO + VOLT)
    c.segment((0.9, y0), (12.5, y0), color="muted", width=0.7, dash="dashed")
    c.segment((0.9, y0), (3.1, y0), color=GIBBS, width=2.4)
    words(c, (2.0, y0 - 0.35), "sodium inside")
    c.segment((9.2, y2), (11.4, y2), color=GIBBS, width=2.4)
    words(c, (10.3, y2 + 0.35), "sodium outside")
    for x, a, b, colour, rows in ((4.5, y0, y1, GIBBS, ("concentration", "12 to 145 mmol/L", "6.4")), (7.3, y1, y2, STOCK, ("voltage", "70 mV", "6.8"))):
        c.path([(x - 0.65, a), (x + 0.65, a), (x + 0.65, b), (x - 0.65, b)], closed=True, color=colour, width=1.0, fill=tint(colour, 0.55), layer=BACK)
        words(c, (x, (a + b) / 2), rows[2])
        up = x < 5
        words(c, (x, b + 0.7 if up else a - 0.35), rows[0], color=colour)
        words(c, (x, b + 0.3 if up else a - 0.75), rows[1], color="mutedtext", size="footnotesize")
    c.segment((3.1, y0), (3.85, y0), color="muted", width=0.7, dash="dotted")
    c.segment((5.15, y1), (6.65, y1), color="muted", width=0.7, dash="dotted")
    c.segment((7.95, y2), (9.2, y2), color="muted", width=0.7, dash="dotted")
    c.arrow((10.3, y0), (10.3, y2 - 0.06), color=GIBBS, width=1.1)
    c.text((10.3, (y0 + y2) / 2), "13.2 kJ/mol", pos="right", color=GIBBS, gap=4)
