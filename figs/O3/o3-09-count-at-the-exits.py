"""O3, Chapter 9, fig:cuh-count-at-the-exits. A thousand guests as dots, with a fixed seed: the rooms at the start and after ten minutes."""

import random

from _o3 import leave
from _o3_09 import A_INK, B_INK, GREY, math, model, np, page, rooms, say
from _o3_ideas import box

from chb.figlib import FULL, figure

SEED, MINUTES = 5, 10


def evening(seed, minutes):
    """The wide door gives each guest a new room in every minute, B with one chance in ten; then 1 or 45 of 100 leave."""
    rng = random.Random(seed)
    inside, out = 1000, [0, 0]
    for _ in range(minutes):
        b = sum(rng.random() < 0.1 for _ in range(inside))
        a = inside - b
        gone = sum(rng.random() < 0.01 for _ in range(a)), sum(rng.random() < 0.45 for _ in range(b))
        inside -= sum(gone)
        out = [out[0] + gone[0], out[1] + gone[1]]
    b = sum(rng.random() < 0.1 for _ in range(inside))
    return inside - b, b, *out


A_IN, B_IN, A_OUT, B_OUT = evening(SEED, MINUTES)
assert A_IN + B_IN + A_OUT + B_OUT == 1000
assert abs(A_IN / B_IN - 9) < 0.6 and abs(B_OUT / A_OUT - 5) < 0.4


@figure("o3-09-count-at-the-exits", size=(FULL, 2.65), kind="particles",
        alt="Two drawings of a hall with two rooms and a wide door. On the left, at the start, 900 dots are in the left room and 100 in "
            "the right one. On the right, after some minutes, the dots left inside are still about nine to one, and the dots outside are "
            "about one to five.")
def views(c):
    page(c, FULL, 2.65)
    rng = np.random.default_rng(3)


    def dots(n, box, ink):
        x0, y0, x1, y1 = box
        cols = max(1, round(math.sqrt(1000 * (x1 - x0) / (y1 - y0))))
        rows = math.ceil(1000 / cols)
        cells = rng.permutation(cols * rows)[:n]
        for k in cells:
            i, j = k % cols, k // cols
            c.circle((x0 + (x1 - x0) * (i + 0.5 + 0.5 * rng.uniform(-1, 1)) / cols, y0 + (y1 - y0) * (j + 0.5 + 0.5 * rng.uniform(-1, 1)) / rows), 0.032,
                     n=12, fill=ink, color=None)


    for x, title, a, b in ((1.15, "start", 900, 100), (7.6, f"after {MINUTES} minutes", A_IN, B_IN)):
        rooms(c, x, 2.4, 4.7, 3.2)
        say(c, x + 2.35, 6.1, title)
        dots(a, (x + 0.1, 2.5, x + 2.25, 5.5), A_INK)
        dots(b, (x + 2.45, 2.5, x + 4.6, 5.5), B_INK)
        say(c, x + 1.17, 2.05, f"{a} in A", color=A_INK)
        say(c, x + 3.53, 2.05, f"{b} in B", color=B_INK)
    c.arrow((6.15, 4.0), (6.95, 4.0), color=GREY, width=1.2)
    x = 7.6
    dots(A_OUT, (x + 0.1, 0.62, x + 2.25, 1.62), A_INK)
    dots(B_OUT, (x + 2.45, 0.62, x + 4.6, 1.62), B_INK)
    c.path([(x, 0.55), (x + 4.7, 0.55), (x + 4.7, 1.7), (x, 1.7)], closed=True, color=GREY, width=0.8)
    c.segment((x + 2.35, 0.55), (x + 2.35, 1.7), color=GREY, width=0.8)
    say(c, x + 1.17, 0.22, f"{A_OUT} came from A", color=A_INK)
    say(c, x + 3.53, 0.22, f"{B_OUT} came from B", color=B_INK)
    say(c, 7.45, 1.12, "outside", pos="left")
    model(c, 1.95, 0.25)
