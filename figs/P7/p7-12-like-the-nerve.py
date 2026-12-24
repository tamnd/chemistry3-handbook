"""P7, Chapter 12, fig:pou-like-the-nerve. Three things with a steady voltage and no total current."""

from _p7 import page
from _p7_14 import words

from chb.figlib import FULL, figure


@figure("p7-12-like-the-nerve", size=(FULL, 2.0), kind="map",
        alt="A table. A silver wire in silver ions: silver leaves and silver comes back, nothing is used up. The wall of a cell: sodium goes in and potassium out, a pump pays. A nail in "
            "salt water: iron goes out and oxygen takes electrons, the iron is used up.")
def nerve(c):
    page(c, FULL, 2.0)
    words(c, (0.3, 3.7, 9.3), ("", "The two traffics", "What is used up"),
          (("Silver in silver ions", "silver leaves, silver comes back", "nothing"), ("The wall of a cell", "sodium goes in, potassium goes out", ("the food that", "drives the pump")),
           ("A nail in salt water", "iron leaves, oxygen takes electrons", "the iron and the oxygen")), 4.55, 1.15, 13.2)
