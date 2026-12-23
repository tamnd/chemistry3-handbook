"""E1, Chapter 6, fig:pan-rules. Four rules for a pan with a coating, each with its reason."""

import random

from _e1 import page
from _e1_06 import STEEL, egg, flame, pan, quad, tint

from chb.figlib import FILL, FULL, MARK, figure

COAT, WOOD = "#3F4650", "#B4824A"


@figure("e1-06-rules-for-a-coated-pan", size=(FULL, 2.1), kind="drawing",
        alt="Four small pictures of a coated pan. First a pan with an egg in it over a small flame: food goes in first, because it holds the heat down. "
            "Second a pan with an egg in it over a small flame: low or medium heat, because the coating begins to break down above 260 degrees. Third a wooden spoon in the pan: no "
            "metal, because it cuts the coating. Fourth a pan whose coating peels: replace it, because it gives off more fumes when it gets too hot.")
def rules(c):
    page(c, FULL, 2.1)
    y = 3.0
    for k in range(4):
        x = 0.45 + 3.4 * k
        pan(c, x, y, 1.7, 0.55, 0.16, STEEL, 0.75)
        if k < 3:
            c.segment((x + 0.1, y + 0.19), (x + 1.6, y + 0.19), color=COAT, width=2.6, layer=MARK)
    egg(c, 1.3, y + 0.21, 1.2, 0.3)
    egg(c, 4.7, y + 0.21, 1.2, 0.3)
    flame(c, 1.3, y - 0.5, 0.25)
    flame(c, 4.7, y - 0.5, 0.25)
    c.text((5.0, y - 0.35), "low", pos="right", gap=0)
    x = 0.45 + 6.8
    c.path([(x + 0.55, y + 0.3), (x + 1.55, y + 1.65), (x + 1.7, y + 1.55), (x + 0.72, y + 0.22)], closed=True, color="#7A5226", width=0.8, fill=WOOD, layer=MARK)
    c.path([(x + 0.4, y + 0.24), (x + 0.42, y + 0.42), (x + 0.62, y + 0.5), (x + 0.82, y + 0.4), (x + 0.8, y + 0.24)], closed=True, color="#7A5226", width=0.8, fill=WOOD, layer=MARK)
    x, rng = 0.45 + 10.2, random.Random(5)
    a = x + 0.1
    while a < x + 1.45:
        b = min(a + rng.uniform(0.15, 0.4), x + 1.6)
        c.segment((a, y + 0.19), (b, y + 0.19), color=COAT, width=2.6, layer=MARK)
        if b < x + 1.5:
            c.segment((b, y + 0.2), (b + 0.12, y + 0.4), color=COAT, width=2.0, layer=MARK)
        a = b + rng.uniform(0.12, 0.25)
    for k, (rule, one, two) in enumerate((("food goes in first", "it holds", "the heat down"), ("low or medium heat", "from 260 °C it", "begins to break down"),
                                         ("no metal in the pan", "it cuts", "the coating"), ("it peels? Replace it", "too hot, it gives", "off more fumes"))):
        x = 1.65 + 3.4 * k
        c.text((x, 1.55), rule, pos="center")
        c.text((x, 0.9), one, pos="center", color="mutedtext")
        c.text((x, 0.45), two, pos="center", color="mutedtext")
