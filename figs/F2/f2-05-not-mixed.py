"""F2, Chapter 5, fig:mak-not-mixed. Two flasks at the ring, and a box of the solution from the neck and from the belly of each."""

import random

from _f2_05 import DEEP, PALE, WATER, flask, outline_of, ring, tint

from chb.figlib import FULL, figure

SODIUM, CHLORIDE = "series1", "series3"
SHARE = {"before": (0, 9), "after": (6, 6)}                       # ions of each kind in the box from the neck and from the belly


def ions(c, box, n, seed):
    """n of each ion in a box, with a distance between them."""
    x0, y0, x1, y1 = box
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, fill="white", color="muted", width=0.9)
    rng, spots = random.Random(seed), []
    while len(spots) < 2 * n:
        p = (rng.uniform(x0 + 0.35, x1 - 0.35), rng.uniform(y0 + 0.35, y1 - 0.35))
        if all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 > 0.68 ** 2 for q in spots):
            spots.append(p)
    for i, p in enumerate(spots):
        c.circle(p, 0.2 if i % 2 else 0.29, fill=SODIUM if i % 2 else CHLORIDE, color=None)


@figure("f2-05-not-mixed", size=(FULL, 2.9), panels=2, kind="particles",
        alt="Two flasks filled to the ring, each with two boxes that show ions. Before the mixing the box from the neck is empty and the box from the belly has nine sodium ions and "
            "nine chloride ions. After it both boxes have six of each.")
def not_mixed(*cs):
    mark = outline_of(100)[1]
    for c, (when, (up, down)) in zip(cs, SHARE.items(), strict=True):
        c.view(-3.6, 9.2, -0.4, 13.0)
        c.caption = f"{when} the mixing"
        if when == "before":
            p = flask(c, (0, 0), 100, fill=PALE)
            for i, z in enumerate((4.2, 3.6, 3.0, 2.4, 1.8)):      # the strong solution lies on the floor
                c.path(ring(p.outline, p.at, None, z), closed=True, color=None, fill=tint(WATER, 0.80 - 0.09 * i))
            c.path([(r, z) for r, z in p.outline], width=0.5)
            c.path([(-r, z) for r, z in p.outline], width=0.5)
        else:
            flask(c, (0, 0), 100, fill=DEEP)
        for box, at, n, seed in (((4.6, 7.0, 8.8, 11.2), (0, mark - 0.7), up, 3), ((4.6, 0.6, 8.8, 4.8), (0.6, 1.4), down, 8)):
            c.path([(at[0] - 0.22, at[1] - 0.22), (at[0] + 0.22, at[1] - 0.22), (at[0] + 0.22, at[1] + 0.22), (at[0] - 0.22, at[1] + 0.22)], closed=True, fill="white", color="muted", width=0.8)
            for e in (1, -1):
                c.segment((at[0] + 0.22, at[1] + e * 0.22), (box[0], box[3] if e == 1 else box[1]), color="muted", width=0.5)
            ions(c, box, n, seed)
