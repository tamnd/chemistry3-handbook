"""O2, Chapter 12, fig:amn-again. The nitrogen atom takes up one chain of four carbon atoms after the other."""

import numpy as np
from _o2_12 import PAIR, PARTNER, PROTON, _smooth, dots, mole, page, words

from chb.figlib import FULL, figure

H = 2.45
ROW = ((0.75, None, "ammonia"), (3.05, "butan-1-amine", "butan-1-amine"), (5.6, "dibutylamine", "dibutylamine"), (8.55, "tributylamine", "tributylamine"), (11.9, "tetrabutylammonium", None))


@figure("o2-12-ammonia-again-and-again", size=(FULL, H), aspect="auto", kind="structure",
        alt="A row of five with arrows between them: ammonia, then a nitrogen atom with one, two, three and four chains of four carbon atoms. The first four have a lone pair and the numbers of their partners, "
            "9.25, 10.66, 11.25 and 9.93. The fifth has a plus and no pair, and the row ends there.")
def again(c):
    page(c, FULL, H)
    y = 3.2
    for k, (x, record, name) in enumerate(ROW):
        if record is None:
            words(c, x, y, r"$\mathrm{NH_3}$", PAIR)
            dots(c, (x - 0.12, y), (x - 0.12, 0), 0.32)
        elif name:
            mole(c, record, x, y, 0.36, pairs=(5,), color="ink")
        else:
            mole(c, record, x, y, 0.36, color="ink")
        words(c, x, 1.35, f"{k}", PAIR if name else PROTON)
        if name:
            words(c, x, 0.5, f"{PARTNER[name]:.2f}", PAIR)
        else:
            words(c, x, 0.5, "no pair: stop", PROTON)
    for a, b in ((1.3, 2.0), (3.95, 4.5), (6.65, 7.2), (9.85, 10.4)):
        c.path(_smooth(np.array([(a - 0.2, 4.95), ((a + b) / 2, 5.3), (b + 0.2, 4.95)])), color="ink", width=1.2, arrow="->")
        words(c, (a + b) / 2, 5.7, "$+$ chain", "muted")
    words(c, 0.1, 1.8, "chains", "muted", pos="right")
    words(c, 0.1, 0.92, "partner", "muted", pos="right")
