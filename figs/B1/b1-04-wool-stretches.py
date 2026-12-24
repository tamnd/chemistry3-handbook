"""B1, Chapter 4, fig:pep-wool. A helix is pulled, and its middle goes over to the stretched form. A picture of the idea."""

import numpy as np
from _b1 import STRUT, page
from _b1_04 import HELIX, STRAND, ribbon
from chb.figlib import FULL, figure

RISE = {"H": 1.53, "E": 3.3}
S = 0.215


def path(kinds):
    """The path of the band along x: a helix with the radius 2.3 Å and 100° for each residue, a strand with a zigzag of 0.9 Å to each side."""
    x, ca, t = 0.0, [], 0.0
    for k, w in enumerate(kinds):
        if w == "H":
            for f in np.arange(4) / 4:                                                 # four points for each residue, so that the band is even
                ca.append((x + 1.53 * f, 2.3 * np.cos(np.radians(t + 100 * f)), 2.3 * np.sin(np.radians(t + 100 * f))))
            t += 100
        else:
            ca.append((x, 0.9 * (-1) ** k, 0.0))
        x += RISE[w]
    return np.array(ca) - [x / 2, 0, 0], x


@figure("b1-04-wool-stretches", size=(FULL, 2.6), kind="drawing",
        alt="Two bands, one above the other. The upper one is a helix with a little more than six turns. The lower one is longer: its left and right parts are still helix, and "
            "the middle is a stretched, folded strand in another colour. Two arrows at its ends pull outwards. Between the two bands one arrow goes "
            "down, with the word pull, and one goes up, with the words let go.")
def draw(c):
    page(c, FULL, 2.6)
    m = FULL * 2.54 / 2
    n = 23
    along, across = np.array([2.0, 0, 0]), np.array([0, 1.1, 1.7])
    ca, first = path("H" * n)
    ribbon(c, ca, ca + along, m, 5.1, 12, 0, S, wide=2.4, n=2)
    kinds = "H" * 8 + "E" * 7 + "H" * 8
    ca, second = path(kinds)
    assert len(kinds) == n and round(second / first, 2) == 1.35
    for a, b, colour in ((31, 40, STRAND), (0, 32, HELIX), (39, 71, HELIX)):
        helix = colour == HELIX
        ribbon(c, ca[a:b], ca[a:b] + (along if helix else across), m, 1.5, 12 if helix else 0, 0, S, wide=2.4, colour=colour, n=2 if helix else 8)
    half = second * S / 2
    c.arrow((m - half - 0.1, 1.5), (m - half - 0.95, 1.5), width=2.4)
    c.arrow((m + half + 0.1, 1.5), (m + half + 0.95, 1.5), width=2.4)
    c.arrow((m - 1.2, 3.9), (m - 1.2, 2.75), width=1.4)
    c.arrow((m + 1.2, 2.75), (m + 1.2, 3.9), width=1.4)
    c.text((m - 1.35, 3.3), STRUT + "pull", pos="left")
    c.text((m + 1.35, 3.3), STRUT + "let go", pos="right")
