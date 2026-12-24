"""O2, Chapter 1, fig:mov-clouds. The full pi cloud of C=O and the empty one, from the edge."""

from _o2 import CENTRE, page
from _o2_01 import edge, petal, say

from chb.figlib import FULL, figure

H = 2.2
OTHER = "#B45309"


@figure("o2-01-full-and-empty-cloud", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Two pictures of C=O from the edge of the flat molecule. Left, the full cloud: small lobes at carbon and large lobes at oxygen, with the same sign on the same side. "
            "Right, the empty cloud: large lobes at carbon that lean outward, and small lobes at oxygen, with opposite signs on the same side.")
def clouds(c):
    page(c, FULL, H)
    y = 2.95
    for x, empty in ((2.45, False), (9.15, True)):
        big, small = 1.75, 0.95
        for s in (1, -1):
            hc, ho = (big, small) if empty else (small, big)
            lean = -0.38 if empty else 0.12
            one, two = (CENTRE, OTHER) if s == 1 else (OTHER, CENTRE)
            petal(c, (x, y + 0.12 * s), (x + lean, y + s * hc), 0.62 * hc / big + 0.08, one, dash="dashed" if empty else "solid", filled=not empty)
            petal(c, (x + 1.5, y + 0.12 * s), (x + 1.5 + (0.12 if empty else -0.12), y + s * ho), 0.62 * ho / big + 0.08, two if empty else one,
                  dash="dashed" if empty else "solid", filled=not empty)
        edge(c, x, y)
        say(c, x + 0.75, 0.45, r"\textbf{empty:} large at carbon" if empty else r"\textbf{full:} large at oxygen")
    c.arrow((5.35, y), (6.75, y), color="muted", width=0.9)
    say(c, 6.05, y + 0.4, "higher", "mutedtext")
    say(c, 6.05, y - 0.4, "in energy", "mutedtext")
