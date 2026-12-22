"""F1, Chapter 11, fig:cha-two-spots. The same two dyes on the scale of the front: the places stay, and the hills get slim."""

import math

from _f1_11 import HEAVY, LIGHT
from _f1_11e import SLOW, SWIFT

from chb.figlib import FULL, figure
from chb.figlib import physics as pl


@figure("f1-11-two-spots", size=(FULL, 2.0), aspect="auto", panels=3, share=True, kind="graph",
        alt="Three graphs of the amount against the way divided by the way of the front. The hills stand at 0.4 and 0.5. After 100 steps they are one broad heap, after "
            "400 steps two hills that touch at their feet, and after 1600 steps two slim peaks far apart.")
def two_spots(*frames):
    for c, steps in zip(frames, (100, 400, 1600), strict=True):
        c.caption = f"{steps:,} steps"
        pl.plot_frame(c, 0.2, 0.7, 0, 1.1, x="", y="", xticks=(0.2, 0.3, 0.4, 0.5, 0.6, 0.7), yticks=(), grid=False)
        for share, color in ((SLOW, HEAVY), (SWIFT, LIGHT)):
            s = math.sqrt(share * (1 - share) / steps)
            c.path([(0.2 + i / 800, math.exp(-(0.2 + i / 800 - share) ** 2 / (2 * s * s))) for i in range(401)], color=color, width=1.6)
