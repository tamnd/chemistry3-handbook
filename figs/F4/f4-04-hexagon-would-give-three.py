"""F4, Chapter 4, fig:cpx-hexagon. Six ligands on a flat hexagon: the three forms of MA4B2."""

import math

from _f4_complex import ball, centre, page, plain
from _f4_tags import MARK, STRUT

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("f4-04-hexagon-would-give-three", size=(FULL, 1.95), aspect="auto", kind="drawing",
        alt="Three flat hexagons with M in the middle, four A and two B. In the first the two B are neighbours. In the second one A "
            "is between them. In the third they are across from each other.")
def hexagon_would_give_three(c):
    page(c, FULL, 1.95)
    ways = {min((b - a) % 6, (a - b) % 6) for a in range(6) for b in range(6) if a != b}
    assert ways == {1, 2, 3}
    for k, (step, words) in enumerate(((1, "neighbours"), (2, "one A between"), (3, "across"))):
        x, y, s, r = 2.25 + 4.48 * k, 2.8, 1.45, 0.34
        at = [(x + s * math.sin(math.radians(60 * j)), y + s * math.cos(math.radians(60 * j))) for j in range(6)]
        for j in range(6):
            (u, v), (p, q) = at[j], at[(j + 1) % 6]
            c.segment((u + r * (p - u) / s, v + r * (q - v) / s), (p - r * (p - u) / s, q - r * (q - v) / s), color="light", width=0.9)
        for j, p in enumerate(at):
            plain(c, (x, y), p, 0.3, r)
            ball(c, p, "B" if j in (0, step) else "A", r)
        centre(c, (x, y), "M")
        c.text((x, 0.4), STRUT + words, color=MARK)
