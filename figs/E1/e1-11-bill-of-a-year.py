"""E1, Chapter 11, fig:led-bill-of-a-year. 1100 lumens, three hours a day: 75, 75 percent less than that, and 9 W (doelighting2021), and 1100 lm at 300 lm for each watt."""

from _e1 import page
from _e1_11 import LIGHT, box, words

from chb.figlib import FULL, figure

HOURS = 3 * 365
LAMPS = (("old bulb", 75), ("tube with powder", 19), ("LED lamp", 9), ("best LEDs of 2014", 1100 / 300))


@figure("e1-11-bill-of-a-year", size=(FULL, 2.0), kind="graph",
        alt="Four bars for the energy of a lamp in a year. Old bulb 82.1 kilowatt hours, tube with powder 20.8, LED "
            "lamp 9.9, best LEDs of 2014 4.0.")
def bill(c):
    page(c, FULL, 2.0)
    for k, (name, watt) in enumerate(LAMPS):
        y, e = 4.1 - 1.0 * k, watt * HOURS / 1000
        words(c, 3.55, y, name, pos="left")
        box(c, 3.7, y - 0.3, 3.7 + 7.0 * e / 82.125, y + 0.3, fill="#FCD34D", color=LIGHT["warm"])
        c.text((3.85 + 7.0 * e / 82.125, y), rf"\strut {e:.1f} kWh", pos="right", gap=0)
