"""T3, Chapter 1, fig:www-opening-one-field-four-times. The canal, the grass, the school and the fence, in four pictures of one field."""

import random

from _t3 import BACK, GREY, MARK, WATER, page, tint, words
from _t3_01 import EARTH, drum, fence, grass, house, person, rect, school, tub
from chb.figlib import FULL, figure


def field(c, x, y, year, seed):
    """One picture of the field: the ground line stands 1.75 cm over (x, y)."""
    g = y + 1.75
    rect(c, x, y, x + 6.35, y + 4.05, GREY, None, width=0.8)
    a, b = x + 1.7, x + 4.65
    ditch = tub(a, b, g, 1.35)
    rect(c, x, y, x + 6.35, g, None, EARTH, 0.72, 0, layer=BACK)
    c.polygon(ditch, fill="#FFFFFF" if year == 1942 else tint(EARTH, 0.5), color=None)
    c.path(ditch, color=EARTH, width=1.4)
    rng = random.Random(seed)
    rows = 1 if year == 1942 else 2
    for r in range(rows):
        for i in range(3 if year == 1942 else 6):
            drum(c, a + 0.5 + 0.36 * i + (0.08 if r else 0), g - 1.33 + 0.44 * r, 0.26, 0.34, lean=rng.uniform(-6, 6) if year > 1942 else 0)
    c.segment((x, g), (a, g), color=EARTH, width=1.6)
    c.segment((b, g), (x + 6.35, g), color=EARTH, width=1.6)
    if year == 1942:
        c.path([(a + 0.17, g - 0.65), (b - 0.17, g - 0.65)], color=WATER, width=1.2)
        grass(c, x + 0.1, a, g, seed=seed)
        grass(c, b, x + 6.25, g, seed=seed + 1)
    else:
        c.segment((a, g), (b, g), color=EARTH, width=1.6)
        grass(c, x + 0.1, x + 6.25, g, seed=seed)
    words(c, x + 0.62, y + 3.68, str(year))
    return g


@figure("t3-01-opening-one-field-four-times", size=(FULL, 3.45), kind="drawing",
        alt="The same field in four pictures. 1942: an open ditch with water, and drums lie on its floor. 1953: the ditch is full "
            "of drums and closed with earth, and grass grows on it. 1955: a school with a flag stands on the grass, and two people "
            "walk to it. 1978: the school and the houses have dark windows, and a fence stands in front.")
def views(c):
    page(c, FULL, 3.45)
    gap = 0.35
    top, low = 4.45, 0.15
    left, right = 0.2, 0.2 + 6.35 + gap
    g = field(c, left, top, 1942, 1)
    person(c, left + 1.0, g, 0.8)
    drum(c, left + 1.35, g, 0.28, 0.36)
    g = field(c, right, top, 1953, 2)
    g = field(c, left, low, 1955, 3)
    school(c, left + 0.35, g, 2.2, 0.75)
    person(c, left + 3.3, g, 0.62)
    person(c, left + 3.7, g, 0.5)
    g = field(c, right, low, 1978, 4)
    school(c, right + 0.35, g, 2.2, 0.75)
    for i in range(6):
        a = right + 0.35 + 2.2 * (i + 0.5) / 6
        rect(c, a - 0.08, g + 0.28, a + 0.08, g + 0.48, "ink", "#111111", 0.2, 0.5, layer=MARK)
    for x in (4.55, 5.5):
        house(c, right + x, g, 0.65, 0.5)
        rect(c, right + x + 0.21, g + 0.15, right + x + 0.45, g + 0.35, "ink", "#111111", 0.2, 0.5, layer=MARK)
    fence(c, right + 0.15, right + 6.2, g, 0.42, 0.3, "#374151")
