"""B3, Chapter 10, fig:swi-many-wrong-places. One right place, better by 15 RT, against 4.6 million others: the weights 3.3 million and 4.6 million."""

import math

from _b3 import GREY, page
from _b3_01 import words
from _b3_10 import BRAKE, dna, place, repressor
from chb.figlib import FULL, figure


@figure("b3-10-many-wrong-places", size=(FULL, 2.85), aspect="auto", kind="drawing",
        alt="Four lines of DNA. On the first is one coloured place with a strong repressor on it and the number 3.3 million. On the three others pale repressors sit here and there, with the number 1 for each place and 4.6 million for all together.")
def wrong_places(c):
    page(c, FULL, 2.85)
    dna(c, 0.3, 5.0, 8.6)
    place(c, 3.6, 5.0, 1.3, BRAKE)
    repressor(c, 3.6, 5.12, 0.95)
    words(c, 9.2, 5.45, "the right place", "right", BRAKE)
    words(c, 9.2, 4.95, f"weight {math.exp(15) / 1e6:.1f} million", "right")
    for k, xs in enumerate(((1.0, 4.4, 7.7), (2.6, 6.0), (1.6, 5.1, 8.1))):
        y = 3.35 - 1.3 * k
        dna(c, 0.3, y, 8.6, pale=0.55)
        for x in xs:
            repressor(c, x, y + 0.1, 0.5, colour="#94A3B8")
    c.text((9.1, 2.15), r"$\left.\rule{0pt}{38pt}\right\}$")
    words(c, 9.5, 2.85, "4.6 million others,", "right")
    words(c, 9.5, 2.35, "weight 1 for each", "right")
    words(c, 9.5, 1.5, "together 4.6 million", "right")
