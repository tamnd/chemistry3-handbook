"""P7, Chapter 5, fig:nst-where-it-comes-back. One number at six places."""

import math

from _p7 import page
from _p7_05 import TEN, heat
from _p7_ideas import box, link

from chb.figlib import FULL, figure

assert [round(v, 1) for v in (TEN, TEN / 2, 1000 * heat(37) * math.log(10))] == [59.2, 29.6, 61.5] and round(2 * TEN) == 118
AROUND = ((2.15, 5.55, ("silver strip: 59 mV", "ions in the water")), (6.73, 6.25, ("copper strip: 30 mV", "ions with two charges")),
          (11.3, 5.55, ("pH electrode: 59 mV", "protons")), (2.15, 1.75, ("nerve, 37 °C: 61.5 mV", "potassium in and out")),
          (6.73, 1.05, ("transistor: 59 mV", "the current")), (11.3, 1.75, ("electrode in a hurry:", "118 mV, the current")))


@figure("p7-05-where-it-comes-back", size=(FULL, 2.95), kind="map",
        alt="A box in the middle says: heat over charge, times the logarithm of ten. Arrows go to six boxes. Silver strip 59 millivolts, copper strip 30, electrode for pH 59, "
            "nerve 61.5 at 37 degrees Celsius, transistor 59, and an electrode in a hurry 118.")
def places(c):
    page(c, FULL, 2.95)
    mid = box(c, 6.73, 3.65, 3.5, 1.3, [r"$\frac{RT}{F}\ln 10$", "heat over charge"], strong=True, line=0.55)
    for x, y, words in AROUND:
        link(c, mid, box(c, x, y, 3.95, 1.15, list(words)))
