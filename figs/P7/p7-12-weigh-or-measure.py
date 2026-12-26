"""P7, Chapter 12, fig:pou-weigh-or-measure. The balance and the current side by side."""

from _p7 import page
from _p7_14 import words

from chb.figlib import FULL, figure


@figure("p7-12-weigh-or-measure", size=(FULL, 2.5), kind="map",
        alt="A table of words. The balance: the metal comes out, it takes weeks to years, it gives the sum of the past, and it needs a clean metal. The small push: the metal stays, it takes a "
            "minute, it gives the rate of today, and it needs the slopes and the area.")
def weigh(c):
    page(c, FULL, 2.5)
    words(c, (0.3, 4.0, 8.7), ("", "The balance", "The small push"),
          (("The metal", "comes out of its place", "stays in its place"), ("Time", "weeks to years", "a minute"), ("You get", "the sum of the past", "the rate of today"),
           ("You need", "a clean metal, twice", "the slopes and the area")), 5.75, 1.15, 13.2)
