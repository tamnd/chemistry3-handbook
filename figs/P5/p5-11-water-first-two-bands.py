"""P5, Chapter 11, fig:pes-water. The measured lines of the first band of water, and a drawn hill for the second band."""

import math

import numpy as np
from _p5 import LOST, STRUT, page, tint
from _p5_11 import Axis, bars
from _p5_11 import rows as read

from chb.figlib import FULL, figure


@figure("p5-11-water-first-two-bands", size=(FULL, 2.4), kind="spectrum",
        alt="An axis of the price from 12 to 17 electronvolts. The first band has one tall line at 12.62 and four small ones up to 13.40. The second band is a broad "
            "smooth hill with its middle at 14.8, and its width and shape are drawn.")
def water(c):
    page(c, FULL, 2.4)
    ax = Axis(c, 0.9, 12.7, 1.25, 12.0, 17.0, range(12, 18), 0, "price in eV")
    grid = np.linspace(13.6, 16.2, 90)
    hill = [(ax(e), 1.25 + 1.5 * math.exp(-((e - 14.8) / 0.52)**2)) for e in grid]
    c.polygon([(ax(13.6), 1.25), *hill, (ax(16.2), 1.25)], fill=tint(LOST, 0.85), color="light", width=0.4)
    c.path(hill, color=LOST, width=1.4, dash="dashed")
    lines = [(12.62 + float(r["above_first_meV"]) / 1000, float(r["share"])) for r in read("water-shares.csv")]
    bars(c, ax, lines, 4.4, width=2.2)
    c.text((ax(12.62), 4.65), "12.62", pos="above", color=LOST)
    c.text((ax(12.8), 3.6), STRUT + "first band, measured:", pos="right")
    c.text((ax(12.8), 3.1), STRUT + r"76 \% in the first line", pos="right")
    c.text((ax(14.8), 2.8), "14.8", pos="above", color=LOST)
    c.text((ax(15.55), 3.6), STRUT + "second band, middle measured,", pos="center")
    c.text((ax(15.55), 3.1), STRUT + "", pos="center")
    c.text((ax(15.4), 2.35), STRUT + "width and shape drawn", pos="right", color="mutedtext")
