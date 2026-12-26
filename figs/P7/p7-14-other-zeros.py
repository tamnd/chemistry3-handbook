"""P7, Chapter 14, fig:abs-other-zeros. Six scales and who sets their zeros."""

from _p7 import page
from _p7_14 import words

from chb.figlib import FULL, figure


@figure("p7-14-other-zeros", size=(FULL, 2.3), kind="map",
        alt="A table with six scales. Height: zero at the sea, set by people, no lowest value. Temperature in degrees Celsius: freezing water, people, -273.15. Temperature in kelvin: 0 K, nature, 0 K. "
            "Energy of formation: the elements, people, none. Table of potentials: hydrogen electrode, people, none. Absolute potential: an electron at rest outside, people, none.")
def zeros(c):
    page(c, FULL, 2.3)
    words(c, (0.3, 4.6, 8.8, 10.9), ("Scale", "Its zero", "Set by", "Lowest value"),
          (("height", "the sea", "people", "none"), ("temperature in °C", "freezing water", "people", "−273.15 °C"), ("temperature in K", "0 K", "nature", "0 K"),
           ("energy of formation", "the elements", "people", "none"), ("table of potentials", "hydrogen electrode", "people", "none"),
           ("absolute potential", "electron at rest outside", "people", "none")), 5.4, 0.78, 13.2)
