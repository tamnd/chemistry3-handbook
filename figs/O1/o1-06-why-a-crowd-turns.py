"""O1, Chapter 6, fig:mir-crowd. Positions of molecules and the mirrored positions, for molecules without a hand and with one."""

import numpy as np
from _o1_06 import IN, LIGHT, ONE, grey, page, plane, polar, tint, words

from chb.figlib import FULL, figure

SPOTS = ((0.95, 4.35, 20), (2.25, 3.55, 105), (0.85, 2.55, 250), (2.2, 1.75, 330))        # place and turn, on the left of the mirror


def shape(c, x, y, turn, hand, m=1, empty=False):
    """A flat picture of a molecule: a bar with arms. Without a hand it has two equal arms, with a hand one arm at the top and a
    small ball at the lower end of the other side. m=-1 is its mirror image."""
    def at(u, v):
        a = polar(turn, u * m) + polar(turn + 90, v)
        return x + a[0], y + a[1]
    col = "muted" if empty else ONE if hand else IN
    kw = {"color": col, "width": 1.1 if empty else 2.4, "dash": "dashed" if empty else "solid"}
    c.segment(at(0, -0.36), at(0, 0.36), **kw)
    c.segment(at(0, 0.36), at(0.34, 0.36), **kw)
    if hand:
        c.segment(at(0, 0.0), at(0.2, 0.0), **kw)
    else:
        c.segment(at(0, 0.36), at(-0.34, 0.36), **kw)
    c.circle(at(0, -0.36), 0.1, n=24, color=col, fill="white" if empty else tint(col, 0.3), width=1.0)


@figure("o1-06-why-a-crowd-turns", size=(FULL, 2.25), aspect="auto", kind="particles",
        alt="Two panels with a broken line as mirror in the middle of each. On the left, shapes without a hand: each shape on the one side has a "
            "partner in the mirrored position. On the right, shapes with a hand: the mirrored positions are drawn as empty outlines.")
def crowd(c):
    page(c, FULL, 2.25)
    for x0, hand, title, below in ((0.25, False, "without a hand", r"$+\varepsilon$ and $-\varepsilon$ cancel"),
                                   (7.05, True, "all of one hand", r"each $+\varepsilon$ is left over")):
        c.rounded_rect(x0, 1.05, x0 + 6.15, 5.05, 0.1, fill=tint(ONE if hand else IN, 0.95), color="light", width=0.8, layer=0)
        m = x0 + 3.07
        plane(c, m, 1.15, m, 4.95)
        for x, y, t in SPOTS:
            shape(c, x0 + x, y, t, hand)
            shape(c, 2 * m - (x0 + x), y, -t, hand, m=-1, empty=hand)
            assert np.isclose(2 * m - (x0 + x) - m, m - x0 - x)
            beside = 0.78 if x < 1.5 else -0.82
            words(c, x0 + x + beside, y + 0.05, r"$+\varepsilon$", LIGHT)
            if not hand:
                words(c, 2 * m - (x0 + x) - beside, y + 0.05, r"$-\varepsilon$", LIGHT)
        words(c, m, 5.35, title)
        c.text((m, 0.65), r"\strut " + below, color="mutedtext", gap=0)
    grey(c, 6.73, 0.2, "the broken line is a mirror along the beam")
