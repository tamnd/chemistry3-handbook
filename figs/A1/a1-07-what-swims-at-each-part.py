"""A1, Chapter 7, fig:edt-crowd. Twenty calcium ions at half way, at the end and at one and a half times the end."""

from _a1_05 import grid_places
from _a1_07 import K10, STRUT, box, free, metal, page, ring

from chb.figlib import FULL, figure

N = 20
STAGES = ((0.5, "half way", "6.25 mL"), (1.0, "at the end", "12.50 mL"), (1.5, "one and a half times", "18.75 mL"))


def count(share):
    """Free calcium, closed claws and free claws, for 20 calcium ions in all."""
    v = 12.5 * share
    cm, cy = 0.125 / (50 + v), 0.125 * share / (50 + v)
    m = free(cm, cy, K10) / cm * N
    closed = round(N - m)
    return N - closed, closed, round(N * share) - closed


COUNTS = [count(s) for s, _, _ in STAGES]
assert COUNTS == [(10, 10, 0), (0, 20, 0), (0, 20, 10)]


@figure("a1-07-what-swims-at-each-part", size=(FULL, 2.45), aspect="auto", kind="particles",
        alt="Three boxes. Half way: 10 free calcium ions and 10 closed claws. At the end: 20 closed claws and nothing else. At one and a half times the end: 20 closed claws and 10 free ones.")
def crowd(c):
    page(c, FULL, 2.45)
    for k, ((_, head, foot), (ca, closed, claws)) in enumerate(zip(STAGES, COUNTS, strict=True)):
        x0 = 0.1 + 4.52 * k
        box(c, x0, 1.55, x0 + 4.2, 5.45, head, foot, fill="#F6FAFD")
        items = ["Ca"] * ca + ["closed"] * closed + ["claw"] * claws
        for i, (what, (x, y)) in enumerate(zip(items, grid_places(len(items), (x0 + 0.15, 1.7, x0 + 4.05, 5.3), seed=7 + k), strict=True)):
            if what == "Ca":
                metal(c, x, y, "Ca", 0.12)
            else:
                ring(c, x, y, 0.23, holds="Ca" if what == "closed" else None, turn=60 + 70 * i)
    for x, words, what in ((1.6, "free calcium", "Ca"), (5.4, "calcium in a claw", "closed"), (10.0, "free claw", "claw")):
        if what == "Ca":
            metal(c, x, 0.4, "Ca", 0.12)
        else:
            ring(c, x, 0.4, 0.23, holds="Ca" if what == "closed" else None)
        c.text((x + 0.38, 0.4), STRUT + words, pos="right", gap=0, color="mutedtext")
