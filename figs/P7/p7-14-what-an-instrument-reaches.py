"""P7, Chapter 14, fig:abs-what-an-instrument-reaches. Four differences."""

from _p7 import page
from _p7_14 import words

from chb.figlib import FULL, figure


@figure("p7-14-what-an-instrument-reaches", size=(FULL, 2.1), kind="map",
        alt="A table with four rows. Copper wire to copper wire: same surroundings, measured by a voltmeter. Just outside one body to just outside another: same surroundings, measured by a swinging plate. "
            "Inside a metal to inside water: different surroundings, not measured. Inside water to just outside: different surroundings, only a sum with chemistry is measured.")
def reaches(c):
    page(c, FULL, 2.1)
    words(c, (0.3, 6.1, 9.1), ("From where to where", "Surroundings", "Can you measure it?"),
          (("copper wire to copper wire", "the same", "yes: voltmeter"),
           ("just outside A to just outside B", "the same", "yes: plate that swings"),
           ("inside a metal to inside the water", "different", "no"),
           (("inside the water to just outside",), "different", ("no: only the sum with", "the pull of the water"))), 4.9, 1.08, 13.2)
