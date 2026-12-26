"""P5, Chapter 11, fig:pes-three-bands. The spectrum of nitrogen for the helium lamp, with the price and the motion as two axes."""

from _p5 import LOST, STRUT, page, says
from _p5_11 import PHOTON, PRICES, Axis, band, bars

from chb.figlib import FULL, figure


@figure("p5-11-three-bands-of-nitrogen", size=(FULL, 2.7), kind="spectrum",
        alt="Three groups of lines on an axis of the price from 15 to 20 electronvolts. The first group begins at 15.58 and has one tall line. The second begins "
            "at 16.70 and is a row of six lines. The third begins at 18.75 and has one tall line. A second axis with the motion runs the other way.")
def spectrum(c):
    page(c, FULL, 2.7)
    ax = Axis(c, 0.9, 12.7, 2.35, 15.0, 20.0, range(15, 21), 0, "price in eV")
    for s, words in (("X", "first band"), ("A", "second band"), ("B", "third band")):
        lines = band(s)
        bars(c, ax, lines, 2.6, width=2.0)
        mid = (lines[0][0] + lines[-1][0]) / 2 if s == "A" else lines[0][0]
        c.text((ax(mid), 5.65), STRUT + words)
        c.text((ax(PRICES[s]), 2.4 + 2.6 * lines[0][1]), f"{PRICES[s]:.2f}", pos="above", size="small", color=LOST)
    y = 1.0
    c.arrow((12.7, y), (0.6, y), color=LOST, width=1.0)
    for t in range(2, 7):
        c.segment((ax(PHOTON - t), y), (ax(PHOTON - t), y - 0.1), color=LOST, width=0.8)
        c.text((ax(PHOTON - t), y - 0.1), f"{t}", pos="below", size="small", gap=2, color=LOST)
    c.text((6.8, 0.25), STRUT + "motion in eV", color=LOST)
    says(c, 13.35, 6.5, "calculated from measured constants")
