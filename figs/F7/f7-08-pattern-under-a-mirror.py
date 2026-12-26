"""F7, Chapter 8, fig:wig-under-mirror. The pattern B2 of water before and after the mirror between its hydrogen atoms."""

import numpy as np
from _f7 import MIRROR, page
from _f7_08 import MODES, WATER, big, mirror, pattern

from chb.figlib import FULL, figure


@figure("f7-08-pattern-under-a-mirror", size=(FULL, 2.2), kind="drawing",
        alt="Left, water in the pattern B2: the arrow of the left hydrogen atom and that of the right one both point to the left, one away from the oxygen atom and one toward it. An orange broken line between them is the mirror. Right, the same molecule after the mirror: each of the three arrows points the opposite way. Between them stands: times minus one.")
def under(c):
    page(c, FULL, 2.2)
    u = MODES["water"][2].arrows
    after = (big(WATER, mirror((0, 1, 0))) @ u.ravel()).reshape(-1, 3)
    assert np.allclose(after, -u)
    for x, arrows, words in ((3.0, u, "before"), (10.4, after, "after")):
        c.segment((x, 1.35), (x, 5.2), color=MIRROR, width=1.4, dash="dashed")
        pattern(c, "water", 2, (x, 3.85), 1.45, 1.05, size=1.3, width=2.0, arrows=arrows)
        c.text((x, 0.55), words, tick=True)
    c.label((3.62, 5.2), r"\sigma(xz)", pos="center", color=MIRROR)
    c.arrow((5.75, 3.4), (7.65, 3.4), color=MIRROR, width=1.5, dash="dashed")
    c.label((6.7, 3.85), r"\times (-1)", pos="center")
