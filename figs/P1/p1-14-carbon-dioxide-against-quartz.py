"""P1, Chapter 14, fig:sti-carbon-dioxide-against-quartz. Solid carbon dioxide and quartz: where the strong bonds end."""

import math

from _p1_14b import S, at, quartz_cut

from chb.figlib import FULL, elements, figure
from chb.figlib import chem as ch

COLOURS = "real"
STEP, REACH = 2.2, 0.62                                  # between two molecules, and from C to O


def dry_ice(c):
    """Molecules of carbon dioxide in rows, each turned against its neighbours, as the crystal has them in a flat cut."""
    n = 0
    for i in range(3):
        for j in range(3):
            p, turn = ((i + 0.5) * STEP, (j + 0.5) * STEP), 35 if (i + j) % 2 else 125
            across = (-math.sin(math.radians(turn)) * 0.09, math.cos(math.radians(turn)) * 0.09)
            for end in (turn, turn + 180):
                q = at(p, end, REACH)
                for s in (-1, 1):
                    c.segment((p[0] + s * across[0], p[1] + s * across[1]), (q[0] + s * across[0], q[1] + s * across[1]), width=1.4)
                elements.atom(c, q, "O", r=0.27, show="none")
            elements.atom(c, p, "C", r=0.27, show="none")
            n += 1
    return n


@figure("p1-14-carbon-dioxide-against-quartz", size=(FULL, 2.6), panels=2, kind="structure",
        alt="Two square cuts. Left: solid carbon dioxide, nine separate molecules of three atoms each, with free room between "
            "them. Right: quartz, where each silicon atom is joined through oxygen atoms to the next ones, and the bonds go on "
            "over the edge of the picture.")
def two_oxides(left, right):
    assert dry_ice(left) == 9
    quartz_cut(right)
    for c, words in ((left, "solid carbon dioxide"), (right, "quartz")):
        ch.box(c, 0, 0, S, S)
        c.caption = words
        c.view(-0.1, S + 0.1, -0.1, S + 0.1)
