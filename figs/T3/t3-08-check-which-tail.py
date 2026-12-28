"""T3, Chapter 8, fig:dgr-check-which-tail. Three tails with twelve carbon atoms each, for the check."""

from _t3 import page, says, words
from _t3_08 import head, left, tail

from chb.figlib import FULL, figure


@figure("t3-08-check-which-tail", size=(FULL, 3.1), kind="structure",
        alt="Three tails on the same head, with the free end on the right. Tail 1 ends in a carbon atom with four carbon neighbours "
            "and has two more branches. Tail 2 is a chain of eleven atoms with one branch, on the seventh atom from the free end. "
            "Tail 3 is straight with twelve atoms.")
def views(c):
    page(c, FULL, 3.1)
    for y, n, br, name in ((6.4, 8, (2, 4, (6, 2)), "1"), (4.0, 11, (4,), "2"), (1.6, 12, (), "3")):
        p = head(c, 2.8, y)
        pts = tail(c, p[0] + 0.45, y, n, step=0.72, branches=br, rise=0.18, up=0.5, width=1.6)
        c.segment(p, pts[0], width=1.6)
        assert n + sum(b[1] if isinstance(b, tuple) else 1 for b in br) == 12
        words(c, 0.35, y, name)
    words(c, 13.1, 7.4, "free end on the right", pos="left", colour="mutedtext")
    says(c, 13.1, 0.4, "invented tails")
