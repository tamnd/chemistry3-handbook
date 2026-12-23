"""A1, Chapter 3, fig:std-supervised. Three moments of one flask on the way to the end point."""

import random

from _a1_03 import STRUT, drop, flask, page, tube

from chb.figlib import FULL, figure

COLOURS = "real"
CLEAR, PINK, PALE = "#EDF4F7", "#EE7FB4", "#F9D3E3"


def cloud(c, x, y, w, n, seed):
    """A cloud of pink below the place where the drop falls in."""
    rnd = random.Random(seed)
    for _ in range(n):
        a, b = rnd.uniform(-1, 1), rnd.uniform(0, 1)
        r = 0.05 + 0.07 * rnd.random()
        c.circle((x + w * a * (1 - 0.6 * b), y - 0.1 - 0.42 * b), r, n=16, fill=PINK if b < 0.5 else "#F4A9CB", color=None)


@figure("a1-03-lab-supervised-view", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="Three times the same flask below a burette. Left the liquid is colourless with a small pink cloud below the drop. In the middle the cloud is large. "
            "Right the whole liquid is pale pink.")
def view(c):
    page(c, FULL, 2.2)
    for k, t in enumerate(("long before the end", "one drop before it", "the end point")):
        x = 2.3 + 4.45 * k
        flask(c, x, 0.95, 2.3, fill=PALE if k == 2 else CLEAR, level=0.52)
        top = 0.95 + 2.3 / 1.6 * 1.15 * 0.52
        if k < 2:
            cloud(c, x, top, (0.2, 0.42)[k], (16, 60)[k], k + 1)
        tube(c, x, 3.45, 2.1, full=(0.8, 0.45, 0.44)[k], fill="#E8F0F4", marks=8)
        if k < 2:
            drop(c, x, 2.75, r=0.075, fill="#E8F0F4", colour="#7895A3")
        c.text((x, 0.45), STRUT + t)
