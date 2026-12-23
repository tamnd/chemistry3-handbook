"""P3, Chapter 7, fig:pot-misconception-much-to-little. Iodine in oil and water: concentrations and chemical potentials."""

from _p3 import page
from _p3_07 import GIBBS, MATTER, RT, WATER, log_mu, tint, words

from chb.figlib import BACK, FULL, figure

COLOURS = "real"
OIL = "#C9A227"
RATIO = 80                                                    # of the concentrations in this model, oil over water
START = -log_mu(RATIO)                                        # how much lower one mole starts in the oil
assert round(START, 1) == -10.9 and abs(START + RT * 4.382) < 0.01


@figure("p3-07-misconception-much-to-little", size=(FULL, 2.7), kind="energy-profile",
        alt="On the left a glass with oil on water. Bars show the concentration of iodine, long in the oil and short in the water, in the "
            "ratio 80 to 1. On the right the same glass, and two levels of the chemical potential of iodine, one in the oil and one in "
            "the water, at the same height.")
def iodine(c):
    page(c, FULL, 2.7)
    # left: the glass with the bars of the concentration
    for x in (1.0, 7.4):
        c.path([(x, 1.2), (x + 1.6, 1.2), (x + 1.6, 3.1), (x, 3.1)], closed=True, color=None, fill=tint(WATER, 0.7), layer=BACK)
        c.path([(x, 3.1), (x + 1.6, 3.1), (x + 1.6, 5.0), (x, 5.0)], closed=True, color=None, fill=tint(OIL, 0.45), layer=BACK)
        c.segment((x, 3.1), (x + 1.6, 3.1), color=WATER, width=0.8)
        c.path([(x, 5.7), (x, 1.2), (x + 1.6, 1.2), (x + 1.6, 5.7)], width=1.2)
        words(c, (x + 0.8, 4.05), "oil")
        words(c, (x + 0.8, 2.15), "water")
    x0, full = 3.0, 2.9
    c.segment((x0, 1.2), (x0, 5.4), width=0.8)
    for y, v in ((4.05, 1.0), (2.15, 1 / RATIO)):
        c.path([(x0, y - 0.4), (x0 + full * v, y - 0.4), (x0 + full * v, y + 0.4), (x0, y + 0.4)], closed=True, color=MATTER, width=0.9, fill=tint(MATTER, 0.5))
        c.text((x0 + full * v, y) if v < 1 else (x0 + full / 2, y), "80" if v == 1 else "1", pos="right" if v < 1 else "center", gap=4)
    words(c, (3.9, 6.25), "concentration")
    # right: the levels
    a = 9.5
    c.arrow((a, 1.2), (a, 5.7), color=GIBBS, width=0.9)
    y = 3.9
    for x, name in ((10.4, "oil"), (12.2, "water")):
        c.segment((x - 0.7, y), (x + 0.7, y), color=GIBBS, width=2.4)
        words(c, (x, y + 0.35), name)
    c.text((10.6, 6.25), "$\\mu$ of iodine", color=GIBBS)
    words(c, (11.3, 2.9), "equal: no net move", color="mutedtext", size="footnotesize")
    words(c, (3.3, 0.5), "unequal")
    words(c, (10.0, 0.5), "equal")
