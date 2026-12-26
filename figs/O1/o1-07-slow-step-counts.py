"""O1, Chapter 7, fig:hil-slow-step-counts. A narrow and a wide door one behind the other, seen from above."""

import random

from _o1_07 import GREY, HILL, WARM, page, tint

from chb.figlib import WIDE, figure


@figure("o1-07-slow-step-counts", size=(WIDE, 2.0), kind="drawing",
        alt="Three rooms in a row, seen from above. The first is full of people and has a narrow door. The second has a wide door and holds one person. The third "
            "fills. An arrow goes through each door.")
def doors(c):
    random.seed(4) # each language gets the same picture
    page(c, WIDE, 2.0)
    lo, hi, mid = 0.75, 4.35, 2.55
    c.path([(3.9, lo), (0.2, lo), (0.2, hi), (3.9, hi)], color="ink", width=1.4)
    c.path([(3.9, lo), (10.6, lo), (10.6, hi), (3.9, hi)], color="ink", width=1.4)
    for x, gap in ((3.9, 0.27), (6.9, 1.25)):
        c.segment((x, lo), (x, mid - gap), color="ink", width=2.4)
        c.segment((x, mid + gap), (x, hi), color="ink", width=2.4)
    full = [(0.6 + 0.52 * i + random.uniform(-0.07, 0.07), lo + 0.38 + 0.57 * j + random.uniform(-0.07, 0.07)) for i in range(6) for j in range(6)]
    for p in full + [(5.5, 2.9)] + [(8.2, 1.4), (9.6, 3.6), (9.9, 1.8), (8.6, 3.0), (9.2, 2.3)]:
        c.circle(p, 0.17, color=GREY, width=0.8, fill=tint(GREY, 0.6))
    c.arrow((3.62, mid), (4.6, mid), color=WARM, width=1.6)
    for y in (mid - 0.7, mid, mid + 0.7):
        c.arrow((6.5, y), (7.5, y), color=HILL, width=1.6)
    c.text((3.9, 4.75), "narrow: it counts", pos="center", color=WARM)
    c.text((6.9, 4.75), "wide", pos="center", color=HILL)
    for x, t in ((2.05, "the start"), (5.4, "nearly empty"), (8.75, "the end")):
        c.text((x, 0.35), t, pos="center")
