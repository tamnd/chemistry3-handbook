"""S1, Chapter 4, fig:wet-not-fair. A test that is not fair: Sam has a large spoon, and Mai has a small one."""

import numpy as np
from _s1 import INK, PEOPLE, Art, ground, page, person, table, towel
from _s1_04 import pouring, test

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-04-not-fair", size=(FULL, 2.75), kind="story",
        alt="Sam and Mai stand at a table, and the grandfather stands between them. In front of each one a kitchen sieve sits on a yellow bowl. A piece of violet cotton lies in the sieve of Sam. He pours water on it from a large spoon, and drops fall into his bowl. A piece of pink wool lies in the sieve of Mai. She pours water on it from a small spoon, and no drop falls.")
def not_fair(c):
    page(c, FULL, 2.75)
    ground(c, 0, 0, 13.46, 6.98)
    person(c, "grandfather", (5.35, 0.1), 0.72, look=(0, -1), legs=False)
    both = (("sam", 2.0, 5.3, "cloth", 3, 0.5), ("mai", 8.1, 10.95, "wool", 0, 0.25))
    for who, x, b, _, _, s in both:
        e = Art(c, (0, 0), s, turn=-100).T((0, 3.3 - 0.45))[0]             # from the end of the handle to the bowl of the spoon
        h = np.array((b, 3.75)) - e
        person(c, who, (x, 0.2), 0.74, left=(-1.05, 2.3), right=tuple((h - (x, 0.2)) / 0.74), look=(0.9, -1), legs=False)
    table(c, 0.1, 13.36, 2.6, 2.0)
    for who, _, b, k, d, s in both:
        towel(Art(c, (b, 1.0)), 1.45)
        test(Art(c, (b, 1.0), 1.1), k, d, 0.2 if d else 0)
        h = pouring(c, (b, 3.75), (b, 2.4), s)
        Art(c).dot(h, 0.2, PEOPLE[who]["skin"], INK, 1.1)
