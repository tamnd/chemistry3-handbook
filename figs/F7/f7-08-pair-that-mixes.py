"""F7, Chapter 8, fig:wig-pair. One of the two stretches of ammonia in the row E, turned by 120 degrees, is a mixture of the two."""

import numpy as np
from _f7 import TURN, around, page
from _f7_08 import AMMONIA, CLASS, MODES, big, pattern

from chb.figlib import FULL, figure


@figure("f7-08-pair-that-mixes", size=(FULL, 2.3), kind="drawing",
        alt="Ammonia from above three times with arrows. Left, the first pattern after a turn by 120 degrees: the longest arrow is now at the hydrogen atom at the upper left. It is equal to minus 0.50 times the first pattern, in which the longest arrow is at the hydrogen atom on the right, plus 0.87 times the second pattern, in which the two hydrogen atoms at the left have the long arrows.")
def pair(c):
    page(c, FULL, 2.3)
    one, two = (MODES["ammonia"][k].arrows for k in (4, 5))
    m = next(q for q in CLASS["C3v"][1] if q[1][0] > 0)
    turned = (big(AMMONIA, m) @ one.ravel()).reshape(-1, 3)
    basis = np.array([one.ravel(), two.ravel()]).T
    # the second pattern of the pair as long as the first one, so that the two numbers are those of a turn
    basis[:, 1] *= np.linalg.norm(one) / np.linalg.norm(two)
    a, b = np.linalg.lstsq(basis, turned.ravel(), rcond=None)[0]
    assert np.allclose(basis @ [a, b], turned.ravel(), atol=1e-6) and abs(a + 0.5) < 1e-6 and abs(b - 0.75 ** 0.5) < 0.01
    for x, u in ((2.0, turned), (6.0, one), (11.1, basis[:, 1].reshape(-1, 3))):
        pattern(c, "ammonia", 4, (x, 3.2), 1.3, 0.85, arrows=u, size=1.1, width=1.9)
    around(c, (2.0, 3.2), 0.62, 5, 110, TURN)
    c.label((4.2, 3.2), rf"= {a:.2f} \times", pos="center")
    c.label((8.95, 3.2), rf"+ {b:.2f} \times", pos="center")
    for x, words in ((2.0, "the first one, turned"), (6.0, "the first one"), (11.1, "the second one")):
        c.text((x, 0.5), words, size="small", tick=True)
