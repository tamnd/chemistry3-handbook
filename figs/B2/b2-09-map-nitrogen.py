"""B2, Chapter 9: map nitrogen."""

from _b2_09 import amino, carbon, page
from _b2_map import Map
from chb.figlib import FULL, figure


@figure("b2-09-map-nitrogen", size=(FULL, 3.5), aspect="auto", kind="map",
        alt="The map of metabolism of this volume. Three streets are lit. One in the colour of nitrogen goes from amino acids to "
            "urea. Two black ones go from amino acids to pyruvate and to the acetyl group. The mark of the reader stands at urea.")
def map_nitrogen(c):
    page(c, FULL, 3.5)
    Map(c, lit=("nitrogen", "amino-carbon"), here="urea")
