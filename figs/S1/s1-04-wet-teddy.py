"""S1, Chapter 4, fig:wet-teddy. Teddy in his coat of kitchen paper, in the rain. Mai and Sam stand under an umbrella."""

from _s1 import Art, page, person, puddle, teddy, thing
from _s1_04 import coat, outside, rain

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-04-wet-teddy", size=(FULL, 3.5), kind="story",
        alt="It rains from grey clouds. Teddy stands in a puddle and looks sad. His coat of white kitchen paper is wet. It has grey spots and holes, and pieces of it lie in the puddle. Mai and Sam stand beside him under a large red "
            "umbrella and look at him.")
def wet_teddy(c):
    page(c, FULL, 3.5)
    outside(c, 13.46, 8.89, 2.2)
    u = Art(c, (10.05, 2.95), 2.3)
    rain(c, 0.4, 13.2, 1.6, 8.2, dry=((7.0, 0, 13.0, 8.6), (2.4, 0.8, 6.0, 5.6)))
    puddle(Art(c, (4.15, 1.05)), 3.1)
    hands = ((-1.75, 1.5), (1.75, 1.5))
    t = teddy(c, (4.15, 1.05), 0.95, left=hands[0], right=hands[1], mood="sad", sit=False)
    coat(t, "kitchen paper", *hands, wet=True)
    for x, y, w in ((1.9, 0.75, 0.3), (6.3, 0.8, 0.36), (5.6, 0.45, 0.22)):
        Art(c, (x, y), w).made([(-1, -0.4), (0.6, -0.5), (1, 0.2), (0.1, 0.55), (-0.8, 0.3)], "kitchen paper")
    thing(u, "umbrella", "plastic")
    person(c, "sam", (11.55, 0.5), 0.68, left=(-1.0, 2.2), right=(1.05, 2.1), mood="o", look=(-1, -0.2))
    person(c, "mai", (8.9, 0.5), 0.68, left=(-1.0, 2.1), right=(1.85, 4.75), mood="o", look=(-1, -0.2))
