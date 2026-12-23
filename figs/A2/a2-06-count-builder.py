"""A2, Chapter 6, fig:cnm-count-builder. Four steps of putting equal groups on a benzene ring, with the kinds of ring atoms: the still picture of
interactive/count-builder."""

from _a2 import page
from _a2_06 import lines, ring

from chb.figlib import FULL, figure

H = 1.95
STEPS = ((("",) * 6, 1, "no group"), (("R", "", "", "", "", ""), 4, "one"), (("R", "R", "", "", "", ""), 3, "two, 1,2"), (("R", "R", "R", "", "", ""), 4, "three, 1,2,3"))


@figure("a2-06-count-builder", size=(FULL, H), aspect="auto", kind="structure",
        alt="Four benzene rings in a row with arrows between them. No group: all six ring atoms have the letter a. One group R: four letters. Two groups side by side: three letters. "
            "Three groups side by side: four letters.")
def builder(c):
    page(c, FULL, H)
    for k, (groups, want, name) in enumerate(STEPS):
        x = 1.5 + 3.4 * k
        kinds = ring(c, x, 2.85, 0.95, groups)
        assert len(kinds) == want
        lines(c, x, 0.82, (name, f"{want} line" + ("s" if want > 1 else "")))
        if k:
            c.arrow((x - 1.95, 2.85), (x - 1.35, 2.85), width=1.2)
