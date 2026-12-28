"""T3, Chapter 5, fig:cbr-past. The rock, the metal, the salt and the complex behind one kilogram of product."""

import math

from _t3 import GONE, GREY, MASS, ROUND, box, link, page, says, tint, words
from _t3_05 import CRUMB, ROCK, bar, beside

from chb.figlib import figure


@figure("t3-05-catalyst-with-a-past", size=(5.3, 3.4), kind="story",
     alt="Five boxes in a row joined by arrows: rock 142 kg, metal 0.71 g, a salt with a question mark, a complex with a question mark, product 1 kg. Below them to one scale of area a large hatched square for 142 kg of rock and a tiny one for one kilogram of product. A note says 2.8 kg of carbon dioxide for the metal, modelled.")
def past(c):
    page(c, 5.3, 3.4)
    b = [box(c, 1.6 + 2.56 * i, 7.3, 2.0, 1.25, t, col) for i, (t, col) in enumerate(((["rock", "142 kg"], GONE), (["metal", "0.71 g"], ROUND), (["a salt", "?"], GREY), (["a complex", "?"], GREY), (["product", "1 kg"], MASS)))]
    for i in range(4):
        link(c, b[i], b[i + 1], width=1.2)
    k = 5.0 / math.sqrt(CRUMB * ROCK)
    bar(c, 0.8, 0.7, 5.0, 5.0, GONE, hatch=True, gap=0.28)
    c.polygon([(8.3, 0.7), (8.3 + k, 0.7), (8.3 + k, 0.7 + k), (8.3, 0.7 + k)], fill=tint(MASS, 0.4), color=MASS, width=0.9)
    c.rounded_rect(1.75, 2.75, 4.85, 3.65, 0.1, fill="white", color=None)
    words(c, 3.3, 3.2, "142 kg of rock")
    beside(c, (8.3 + k, 0.9), "1 kg of product", "right", 0.2)
    words(c, 9.7, 4.6, "2.8 kg of CO₂e behind the metal,", colour="ink")
    words(c, 9.7, 4.15, "modelled in 2014", colour="mutedtext")
    c.segment((0.5, 0.7), (13.0, 0.7), color=GREY, width=0.8)
    says(c, 13.2, 2.4, "computed for 1000 turns")
