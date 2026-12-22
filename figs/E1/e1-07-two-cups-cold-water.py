"""E1, Chapter 7, fig:bak-two-cups-cold-water. Baking soda and baking powder a few seconds after they fell into cold water."""

import random

from _e1_07 import WATER, glass, page

from chb.figlib import FILL, FULL, figure

H = 2.6


def settled(c, x, y, w):
    """White powder at the bottom of a glass, with some grains on their way down."""
    c.path([(x - w / 2, y), (x - 0.42 * w, y + 0.14), (x - 0.1 * w, y + 0.34), (x + 0.2 * w, y + 0.26), (x + 0.44 * w, y + 0.12), (x + w / 2, y)], closed=True,
           color="muted", width=0.7, fill="white", layer=FILL)
    rnd = random.Random(3)
    for _ in range(34):
        c.circle((x + 0.42 * w * rnd.uniform(-1, 1), y + 0.3 + 1.6 * rnd.random() ** 2), 0.022, n=10, color="muted", fill="white", width=0.4)


@figure("e1-07-two-cups-cold-water", size=(FULL, H), kind="drawing",
        alt="Two equal glasses with the same water. In the left one white powder lies at the bottom, and the water is clear and still. In the right one the water is "
            "full of small bubbles, and a layer of foam stands on it.")
def two_cups(c):
    page(c, FULL, H)
    c.segment((0.6, 0.95), (12.9, 0.95), color="muted", width=1.2)
    glass(c, 3.7, 1.0, 3.0, 4.6, 2.6, WATER)
    settled(c, 3.7, 1.0, 3.0)
    glass(c, 9.75, 1.0, 3.0, 4.6, 2.6, WATER, k=0.9, foam=1.35, n=130, seed=4)
    c.text((3.7, 0.4), "baking soda")
    c.text((9.75, 0.4), "baking powder")
    c.text((3.7, 6.1), "clear and still", color="mutedtext")
    c.text((9.75, 6.1), "white, and it foams", color="mutedtext")
