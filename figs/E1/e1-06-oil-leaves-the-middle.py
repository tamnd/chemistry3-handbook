"""E1, Chapter 6, fig:pan-dry-spot. Oil flees from the hot middle of a pan, in three pictures."""

import math

from _e1 import FAT, page
from _e1_06 import HOT, STEEL, flame, quad, tint

from chb.figlib import FILL, FULL, MARK, figure

STATES = (("the oil lies level", lambda u: 0.42), ("the middle gets thin", lambda u: 0.13 + 0.4 * u**2), ("a dry spot opens", lambda u: 0.0 if u < 0.27 else 0.62 * math.sqrt(u - 0.27)))


@figure("e1-06-oil-leaves-the-middle", size=(FULL, 1.75), kind="drawing",
        alt="Three cuts through the same pan over a flame. First a level layer of oil covers the floor. Then the layer is thin in the middle and "
            "thick at the rim, with arrows that point outward. Last the middle is bare, with oil only at the two sides.")
def leaves(c):
    page(c, FULL, 1.75)
    y, half = 1.95, 1.85
    for k, (words, h) in enumerate(STATES):
        x = 2.1 + 4.6 * k
        quad(c, x - half, y - 0.22, x + half, y, color=None, fill=tint(STEEL, 0.4), layer=FILL)
        lay = [(u / 40, h(abs(u) / 40)) for u in range(-40, 41)]
        for part in ([p for p in lay if p[0] < 0 and p[1] > 0], [p for p in lay if p[0] > 0 and p[1] > 0]) if k == 2 else (lay,):
            c.path([(x + u * (half - 0.05) + (0.33 * u * t if abs(u) == 1 else 0), y + t) for u, t in part] + [(x + u * (half - 0.08), y) for u, _ in part[::-1]], closed=True,
                   color=None, fill=tint(FAT, 0.35), layer=FILL)
        for s in (-1, 1):
            c.path([(x + s * half, y - 0.22), (x + s * (half + 0.3), y + 0.95), (x + s * (half + 0.12), y + 0.95), (x + s * (half - 0.08), y)], closed=True, color=None, fill=tint(STEEL, 0.4), layer=FILL)
            if k:
                c.arrow((x + s * 0.55, y + 0.78 + 0.1 * k), (x + s * 1.35, y + 0.88 + 0.1 * k), color=FAT, width=1.4)
        flame(c, x, 0.95, 0.42)
        c.text((x, 0.4), words, pos="center")
        if k == 2:
            c.arrow((x, y + 1.3), (x, y + 0.08), color=HOT, width=1.2, layer=MARK)
            c.text((x, y + 1.6), "here food sticks", pos="center")
        if k == 1:
            c.text((x, y + 1.6), "the cool rim pulls harder", pos="center")
