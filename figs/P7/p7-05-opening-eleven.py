"""P7, Chapter 5, fig:nst-opening-eleven. The page of 1954 with a strip of paper over seven rows."""

from _p7 import STRUT, page
from _p7_05 import PAGE, ROWS, WARMTH

from chb.figlib import FULL, MARK, figure

LEFT, STEP = 1.95, 1.06


@figure("p7-05-opening-eleven", size=(FULL, 2.75), kind="drawing",
        alt="A table with eleven columns for the temperatures 0 to 90 degrees Celsius and eight rows from 0.001 to 0.1 moles of acid in a kilogram of water. The top row "
            "has eleven voltages, from 0.56330 to 0.6043 volts. A strip of paper lies over the other seven rows, with a question mark and the words: 77 numbers.")
def opening(c):
    page(c, FULL, 2.75)
    top = 5.75
    c.text((0.85, 6.6), STRUT + "mol/kg")
    c.text((7.2, 6.6), STRUT + "temperature in °C, and the voltage in volts")
    for k, t in enumerate(WARMTH):
        c.text((LEFT + STEP * k, 6.05), STRUT + str(t), color="mutedtext")
        n = 4 if t >= 80 else 5
        c.text((LEFT + STEP * k, 5.38), STRUT + f"{PAGE[ROWS[0], t] / 1000:.{n}f}"[1:], tick=True)
    c.segment((0.2, top), (13.2, top), width=0.9)
    for k, m in enumerate(ROWS):
        c.text((0.85, 5.38 - 0.64 * k), STRUT + f"{m:g}")
    c.segment((1.4, 0.45), (1.4, 6.3), width=0.6)
    c.path([(1.48, 0.35), (13.2, 0.55), (13.12, 5.12), (1.55, 4.98)], closed=True, width=0.9, fill="#EFE6D2", layer=MARK)
    c.path([(1.48, 0.35), (13.2, 0.55), (13.21, 0.48), (1.49, 0.28)], closed=True, color=None, fill="#B8AD93", layer=MARK)
    c.text((7.3, 3.1), STRUT + "77 numbers", size="large")
    c.text((7.3, 2.4), STRUT + "What do they say?", size="large")
