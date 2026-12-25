"""M1, Chapter 4, fig:stg-opening-lump-or-thread. The same thousand units in 50 chains and in 5 chains, each to scale, and what a pull does."""

import random

from _m1_04 import LOOSE, ONE, WRONG, coil, crowd, page, panel, words

from chb.figlib import FULL, figure


def pull(c, x, y, breaks):
    """A lump with a thread that somebody pulls up, with its middle at (x, y)."""
    c.path([(x - 0.75, y), (x - 0.7, y + 0.35), (x - 0.25, y + 0.5), (x - 0.05, y + 0.75), (x + 0.05, y + 0.75), (x + 0.25, y + 0.5), (x + 0.7, y + 0.35), (x + 0.75, y)],
           closed=True, color=LOOSE, width=1.0, fill="#F4E3BE")
    if breaks:
        c.path([(x, y + 0.75), (x + 0.02, y + 1.0)], color=LOOSE, width=2.0)
        c.path([(x, y + 1.35), (x, y + 1.75)], color=LOOSE, width=2.0)
        c.arrow((x, y + 1.8), (x, y + 2.3), color="muted")
    else:
        c.path([(x, y + 0.75), (x, y + 1.75)], color=LOOSE, width=2.0)
        c.arrow((x, y + 1.8), (x, y + 2.3), color="muted")


@figure("m1-04-opening-lump-or-thread", size=(FULL, 2.75), kind="particles",
        alt="Two panels with bent lines. Left: 95 of 100 ends have joined, and there are fifty short lines. Below, a thread that is pulled from a lump has broken. "
            "Right: 99.5 of 100 ends have joined, and there are five long lines that fill the same space. Below, the thread holds.")
def lump(c):
    page(c, FULL, 2.75)
    for x0, links, seed, head, colour, breaks in ((0.15, 950, 4, "95 of 100 ends have joined", WRONG, True), (6.85, 995, 1, "99.5 of 100 ends have joined", ONE, False)):
        chains = crowd(1000, links, seed)
        assert len(chains) == 1000 - links and sum(chains) == 1000
        panel(c, x0, 0.2, x0 + 4.75, 6.05, k=0.97)
        dice = random.Random(7)
        for n in chains:
            c.path(coil(n, (x0 + 0.15, 0.35, x0 + 4.6, 5.9), dice), color=colour if breaks else ONE, width=0.9)
        words(c, x0 + 3.2, 6.55, head)
        pull(c, x0 + 5.65, 2.0, breaks)
        words(c, x0 + 5.65, 1.45, "breaks" if breaks else "holds")
