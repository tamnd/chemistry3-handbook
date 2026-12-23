"""S14, Chapter 3, fig:brg-problem-powder. One grain gives spots, a dozen give more, and a fine powder gives rings."""

import math
import random

from _s14_03 import FILL, LAMBDA, SALT, STRUT, bragg, page

from chb.figlib import FULL, figure

FAR = 2.3                                          # cm of the page for the way from the powder to the plate
RINGS = [FAR * math.tan(math.radians(2 * bragg(SALT / math.sqrt(m)))) for m in (4, 8, 12)]
assert LAMBDA == 110


@figure("s14-03-problem-powder", size=(FULL, 2.15), kind="spectrum",
        alt="Three square plates, each with a large spot in the middle. Behind one crystal there are three small spots. Behind a dozen crystals there are many spots, and they stand at only three distances from the middle. Behind a fine powder there are three thin rings at the same three distances.")
def powder(c):
    page(c, FULL, 2.15)
    rnd = random.Random(7)
    for k, words in enumerate(("one crystal", "a dozen crystals", "a fine powder")):
        x, y = 2.27 + 4.46 * k, 3.15
        c.rounded_rect(x - 2.05, y - 2.05, x + 2.05, y + 2.05, 0.08, color="muted", width=0.8, fill="#EFE8D9", layer=FILL)
        c.circle((x, y), 0.24, color=None, fill="#2B2F36")
        for r, w in zip(RINGS, (2.0, 1.6, 1.0)):
            if k == 2:
                c.circle((x, y), r, color="#4B5058", width=w)
                continue
            for i in range(1 if k == 0 else 12):
                t = {0: rnd.uniform(0, 360), 1: 30 * i + rnd.uniform(-13, 13)}[k]
                c.circle((x + r * math.cos(math.radians(t)), y + r * math.sin(math.radians(t))), 0.03 + 0.03 * w, color=None, fill="#2B2F36")
        c.text((x, 0.55), STRUT + words)
