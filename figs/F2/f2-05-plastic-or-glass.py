"""F2, Chapter 5, fig:mak-plastic-or-glass. A strong base in glass and in polyethylene, and brown glass for what light would change."""

import random

from _f2_05 import PALE, PUSH, STEEL, WATER, tint

from chb.figlib import FULL, figure

GLASS, BROWN = "#6F8796", "#8A5A2B"
T = 0.45


def bottle(c, colour, eaten=False, fill=PALE):
    """A bottle in section with a wall of the thickness T. eaten=True takes small bites out of the inside."""
    out = [(-1.2, 8.6), (-1.2, 7.6), (-3.0, 6.4), (-3.0, 0), (3.0, 0), (3.0, 6.4), (1.2, 7.6), (1.2, 8.6)]
    inn = [(1.2 - T, 8.6), (1.2 - T, 7.6 - 0.1), (3.0 - T, 6.2), (3.0 - T, T), (-3.0 + T, T), (-3.0 + T, 6.2), (-1.2 + T, 7.5), (-1.2 + T, 8.6)]
    c.path([(-3.0 + T, T), (3.0 - T, T), (3.0 - T, 5.2), (-3.0 + T, 5.2)], closed=True, color=None, fill=fill)
    c.segment((-3.0 + T, 5.2), (3.0 - T, 5.2), color=WATER, width=0.8)
    c.path(out + inn, closed=True, fill=tint(colour, 0.5), color=colour, width=0.8)
    if eaten:
        rng = random.Random(6)
        for s in (-1, 1):
            for z in (1.0, 1.9, 2.9, 3.8, 4.6):
                c.circle((s * (3.0 - T), z), 0.2, fill=fill, color=None)
                c.circle((s * (2.05 - rng.uniform(0, 0.9)), z + rng.uniform(-0.2, 0.2)), 0.13, fill=tint(colour, 0.2), color=colour, width=0.5)
    c.rounded_rect(-1.4, 8.5, 1.4, 9.6, 0.12, fill=tint(STEEL, 0.4), width=0.8)


@figure("f2-05-plastic-or-glass", size=(FULL, 2.7), panels=3, kind="drawing",
        alt="Three bottles in section. In the first, of glass, small bites are missing from the wall and pieces of it are in the base. In the second, of polyethylene, the wall is whole. "
            "The third is of brown glass, and an arrow of light ends at its wall.")
def choice(a, b, d):
    for c, cap in ((a, "a base in glass"), (b, "a base in plastic"), (d, "silver nitrate")):
        c.view(-5.6, 5.6, -1.6, 10.2)
        c.caption = cap
    bottle(a, GLASS, eaten=True)
    a.text((0, -0.2), "it takes some of the wall", pos="below", color=PUSH)
    bottle(b, "#9BA7A0")
    b.text((0, -0.2), "polyethylene", pos="below")
    bottle(d, BROWN)
    d.path([(-5.3, 7.0), (-3.15, 4.6)], color="#D9A400", width=2.0, arrow="->")
    d.text((-4.3, 7.3), "light", pos="above", gap=0)
    d.text((0, -0.2), "brown glass", pos="below")
