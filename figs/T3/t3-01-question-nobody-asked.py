"""T3, Chapter 1, fig:www-question-nobody-asked. Four useful things with an empty speech box beside each."""

import random

from _t3 import GONE, MARK, MASS, page, tint, words
from _t3_01 import EARTH, grass, rect, speech
from chb.figlib import FULL, figure


def scene(c, x, y, lines, kind):
    """One useful thing with its words under it, and the empty box to the right."""
    if kind == "field":
        c.segment((x, y), (x + 1.7, y), color=EARTH, width=1.8)
        grass(c, x + 0.05, x + 1.7, y, seed=5)
        c.circle((x + 0.85, y + 0.85), 0.36, fill=tint("#B8860B", 0.6), color="#8F6B00", width=1.1)
        words(c, x + 0.85, y + 0.85, r"\$1")
    elif kind == "car":
        c.polygon([(x, y + 0.2), (x, y + 0.62), (x + 0.45, y + 0.68), (x + 0.65, y + 1.05), (x + 1.2, y + 1.05), (x + 1.42, y + 0.68), (x + 1.7, y + 0.6), (x + 1.7, y + 0.2)],
                  fill=tint(MASS, 0.6), color=MASS, width=1.0)
        for a in (0.4, 1.3):
            c.circle((x + a, y + 0.2), 0.2, fill="#FFFFFF", color="ink", width=1.4, layer=MARK)
    elif kind == "cold":
        rect(c, x + 0.45, y, x + 1.25, y + 1.35, MASS, MASS, 0.8)
        c.segment((x + 0.45, y + 0.85), (x + 1.25, y + 0.85), color=MASS, width=1.0)
        for a in (0.45, 1.0):
            c.segment((x + 0.58, y + a), (x + 0.58, y + a + 0.2), color=MASS, width=1.8)
    else:
        rect(c, x + 0.25, y, x + 0.95, y + 0.9, MASS, MASS, 0.8)
        rect(c, x + 0.35, y + 0.9, x + 0.85, y + 1.08, MASS, MASS, 0.5)
        rng = random.Random(6)
        for _ in range(16):
            c.circle((x + 1.05 + 0.7 * rng.random(), y + 0.6 + 0.6 * rng.random()), 0.03, fill=GONE, color=GONE, width=0.3)
    words(c, x + 0.85, y - 0.48, lines, line=0.38)
    speech(c, x + 2.95, y - 0.15, x + 5.9, y + 1.25, (x + 2.2, y + 0.55))


@figure("t3-01-question-nobody-asked", size=(FULL, 3.0), kind="drawing",
        alt="Four rows in two columns. A field for one dollar, a petrol that does not knock, a gas that cools the kitchen, a powder"
            " that kills insects. Beside each picture stands an empty speech box with a dashed edge.")
def views(c):
    page(c, FULL, 3.0)
    scene(c, 0.7, 5.0, ["a field", "for one dollar"], "field")
    scene(c, 7.3, 5.0, ["petrol that", "does not knock"], "car")
    scene(c, 0.7, 1.3, ["a gas that", "cools the kitchen"], "cold")
    scene(c, 7.3, 1.3, ["a powder", "against insects"], "powder")
