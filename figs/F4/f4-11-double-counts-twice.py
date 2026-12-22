"""F4, Chapter 11, fig:han-copies. How the atoms of a double or triple bond are counted: a copy of the far atom for each extra line."""

import numpy as np
from _f4_11 import SMILES, branches, disc, note, of_groups, page, sphere, tint

from chb.figlib import FULL, figure

COLOURS = "real"
SHOWN = (("CHO", 2, "O"), ("C=C", 2, "C"), ("CN", 3, "N"))


def ray(o, a, r):
    return np.asarray(o, float) + r * np.array([np.cos(np.radians(a)), np.sin(np.radians(a))])


@figure("f4-11-double-counts-twice", size=(FULL, 1.9), aspect="auto", kind="drawing",
        alt="Three groups, each with the way it is counted. C with a double bond to O and one H counts as O, O, H, where the second O is a "
            "copy with a broken edge. C with a double bond to C and one H counts as C, C, H. C with a triple bond to N counts as N, N, N "
            "with two copies.")
def double_counts_twice(c):
    page(c, FULL, 1.9)
    for k, (name, lines, far) in enumerate(SHOWN):
        x = 0.55 + 4.5 * k
        node = branches(of_groups(SMILES.get(name, name), "[H]"), 0)[0]
        (three,) = sphere(node, 1)
        assert sum(a.copy for a in three) == lines - 1 and three[0].symbol == far
        c.rounded_rect(x - 0.35, 0.1, x + 3.9, 4.65, 0.12, color=None, fill=tint("accent", 0.93), layer=0)
        for y, count in ((3.55, False), (1.7, True)):
            o = (x + 1.35, y)
            c.segment((x + 0.25, y), o, width=1.2)
            real = [a for a in three if not a.copy]
            spots = {1: (0,), 2: (32, -32), 3: (42, 0, -42)}
            some = three if count else real
            for a, at in zip(some, spots[len(some)]):
                q = ray(o, at, 1.05)
                if a.copy:
                    c.segment(o, q, color="muted", width=1.1, dash="dashed")
                elif not count and a.symbol == far and a is three[0]:
                    n = ray((0, 0), at + 90, 0.075)
                    for t in ((-1, 1) if lines == 2 else (-1.4, 0, 1.4)):
                        c.segment(np.asarray(o) + t * n, q + t * n, width=1.1)
                else:
                    c.segment(o, q, width=1.2)
                disc(c, q, a.symbol, a.copy)
            disc(c, o, "C")
        note(c, (x + 1.78, 0.42), "counts as " + ", ".join(a.symbol for a in three))
