"""S14, Chapter 9, fig:gec-turn-the-pentanes. Two neighbours of the chain and two of the cross, with lines between the hydrogen atoms that
nearly touch. The moving figure is interactive/turn-the-pentanes."""

import numpy as np
from _s14 import MARK, page
from _s14_09 import mol
from _s14_09_pairs import CLOSE, PAIRS, near

from chb.figlib import FULL, figure, models

TWO = (("chain", "pentane", 3.35, "two chains"), ("cross", "2-2-dimethylpropane", 10.1, "two crosses"))
SCALE, TILT = 0.5, 12


@figure("s14-09-turn-the-pentanes", size=(FULL, 2.6), kind="molecule-3d",
        alt="Left: two molecules of pentane lie on each other along their whole length, and 17 teal lines join hydrogen atoms that are closer than 340 pm. Right: two "
            "molecules of 2,2-dimethylpropane touch only in the middle, with 10 such lines.")
def pairs(c):
    page(c, FULL, 2.6)
    for key, file, x, words in TWO:
        pair, view = PAIRS[key], {"turn": 12, "tilt": TILT, "at": (x, 3.75), "scale": SCALE}
        one, two = np.array(pair["one"]), np.array(pair["two"])
        lines = near(pair)
        parts = models.pieces(c, mol(file), xyz=two, **view)
        for i, j in lines:
            (p, z, _), (q, w, _) = models._place(one[i], **view), models._place(two[j], **view)
            parts.append(((z + w) / 2, lambda p=p, q=q: c.segment(p, q, color=MARK, width=1.8)))
        models.molecule(c, mol(file), xyz=one, more=parts, **view)
        c.text((x, 0.5), f"{words}: {len(lines)} close pairs", color=MARK)
    assert CLOSE == 3.4
