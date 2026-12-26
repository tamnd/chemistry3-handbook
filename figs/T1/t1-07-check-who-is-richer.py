"""T1, Chapter 7, check question. Two boxes with two kinds of molecules: which one was the liquid?"""

import random

from _t1 import page, words
from _t1_07 import GREY, rect

from chb.figlib import FULL, figure

H = 2.2


@figure("t1-07-check-who-is-richer", size=(FULL, H), kind="particles",
        alt="Two closed boxes with 16 circles each. In box 1 there are 4 open circles, the light molecules, and 12 full circles, the heavy ones. In box 2 there are 12 open circles and 4 full ones.")
def way(c):
    page(c, FULL, H)
    luck = random.Random(4)
    for x, name, light in ((1.6, "box 1", 4), (7.6, "box 2", 12)):
        rect(c, x, 1.0, x + 4.2, 5.0, width=1.3)
        kinds = [1] * light + [0] * (16 - light)
        luck.shuffle(kinds)
        for k, open_ in enumerate(kinds):
            i, j = divmod(k, 4)
            p = (x + 0.6 + 1.0 * j + luck.uniform(-0.12, 0.12), 1.5 + 1.0 * i + luck.uniform(-0.12, 0.12))
            c.circle(p, 0.24, color="ink", width=1.3, fill="white" if open_ else GREY)
        words(c, x + 2.1, 0.5, name)
