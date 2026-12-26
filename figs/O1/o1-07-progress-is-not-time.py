"""O1, Chapter 7, fig:hil-progress-is-not-time. The energy of one molecule against the time, and the same passage against the progress."""

import math
import random

from _o1_07 import HILL, WARM, frame, half, page, tint, tries, way, words

from chb.figlib import FULL, figure

HEIGHT = 100                                               # kJ/mol: ten hours, and 0.16 ps for the passage
assert words(half(HEIGHT)) == "10 hours" and f"{1e12 / tries():.2f}" == "0.16"


@figure("o1-07-progress-is-not-time", size=(FULL, 3.0), kind="drawing",
        alt="Above: the energy of one molecule against the time. It trembles at the bottom for ten hours, then there is one thin line upwards and down to a lower "
            "place. Below: the thin line opened out into a broad hill against the progress of the reaction.")
def two(c):
    random.seed(7) # each language gets the same picture
    page(c, FULL, 3.0)
    frame(c, 0.9, 4.75, 13.0, 7.05, "", "energy")
    c.text((13.0, 4.7), "time", pos="below left", gap=3)
    low = [(1.0 + 0.045 * k, 5.3 + 0.09 * random.uniform(-1, 1) + 0.05 * math.sin(k)) for k in range(170)]
    x = low[-1][0]
    c.path(low, color=HILL, width=0.9)
    c.path([low[-1], (x + 0.03, 6.85), (x + 0.06, 4.98)], color=WARM, width=1.4)
    c.path([(x + 0.06 + 0.045 * k, 4.98 + 0.05 * random.uniform(-1, 1)) for k in range(80)], color=HILL, width=0.9)
    c.text((4.7, 5.75), "ten hours of waiting", pos="center")
    c.text((x + 0.25, 6.6), "0.16 ps", pos="right", gap=0, color=WARM)
    frame(c, 0.9, 0.75, 13.0, 3.75, "progress of the reaction", "")
    c.segment((x, 4.9), (2.4, 3.55), color="light", width=0.8)
    c.segment((x + 0.06, 4.9), (11.5, 3.55), color="light", width=0.8)
    way(c, (1.9, 6.6, 11.9), (1.75, 3.4, 1.15), half=0.55, colour=WARM, width=1.8)
    c.circle((1.9, 1.75), 0.13, color=HILL, width=0.9, fill=tint(HILL, 0.3))
    c.text((1.15, 1.45), "the whole waiting", pos="right", gap=0, color=HILL)
    c.text((6.6, 2.6), "the 0.16 ps", pos="center", color=WARM)
