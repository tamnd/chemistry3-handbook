"""P3, Chapter 13, fig:sqz-check-read-the-map. Three curves against the temperature without their pressures."""

from _p3_13 import ATM, LEAF, PLUM, SKY, page, ph, share, words

from chb.figlib import FULL, figure

COLOURS = "real"
NAMES = {"R": 300, "P": 100, "Q": 10}


@figure("p3-13-check-read-the-map", size=(FULL, 3.1), kind="graph",
        alt="The share of ammonia at balance against the temperature from 300 to 550 degrees Celsius. Three curves fall. The "
            "highest is named R, the middle one P and the lowest Q.")
def check_read_the_map(c):
    page(c, FULL, 3.1)
    f = ph.Frame(c, (300, 550), (0, 70), box=(1.6, 1.05, 10.6, 6.9))
    f.axes("t", "\\text{ammonia}", "°C", "percent", xticks=(300, 350, 400, 450, 500, 550), yticks=(0, 10, 20, 30, 40, 50, 60, 70))
    ts = [300 + 2.5 * k for k in range(101)]
    for name, p in NAMES.items():
        colour = {"R": PLUM, "P": LEAF, "Q": SKY}[name]
        f.curve((ts, [100 * share(t + 273.15, p * ATM) for t in ts]), color=colour, width=1.9)
        words(c, f(550 if p > 10 else 390, 100 * share(823.15 if p > 10 else 663.15, p * ATM)), name, pos="right" if p > 10 else "above right", color=colour, gap=4)
