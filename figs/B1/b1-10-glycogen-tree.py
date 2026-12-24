"""B1, Chapter 10, fig:swe-tree. The first six tiers of a tree in which each chain carries two chains."""

import numpy as np
from _b1 import page
from _b1_10 import CENTRE, GREY, OTHER, heading, polar, say
from chb.figlib import FULL, figure

H, TIERS, STEP = 3.4, 6, 0.64


@figure("b1-10-glycogen-tree", size=(FULL, H), kind="drawing",
        alt="A round tree, seen from above. From a grey ball in the middle one line goes out. It carries two lines, each of these two more, and so on, up to six tiers. The 32 lines of the last tier are green and end in dots on a circle. A list at the right gives the number of chains in each tier: 1, 2, 4, 8, 16 and 32, together 63.")
def f(c):
    page(c, FULL, H)
    o = np.array([4.2, 4.3])
    lines = []

    def grow(tier, start, angle):
        end = o + (0.2 + tier * STEP) * polar(angle)
        lines.append((tier, start, end))
        if tier < TIERS:
            for s, part in ((-1, 0.62), (1, 0.86)):
                grow(tier + 1, start + part * (end - start), angle + s * 180 / 2 ** tier)

    grow(1, o, 90)
    assert len(lines) == 2 ** TIERS - 1
    for tier, a, b in lines:
        last = tier == TIERS
        c.segment(a, b, color=CENTRE if last else GREY, width=1.5 if last else 1.9)
        if last:
            c.circle(b, 0.08, color="white", width=0.4, fill=CENTRE)
    c.circle(o, 0.26, color="white", width=0.8, fill=OTHER)
    heading(c, 9.9, 7.75, "tier")
    heading(c, 11.9, 7.75, "chains")
    for k in range(TIERS):
        ink = CENTRE if k == TIERS - 1 else "ink"
        say(c, 9.9, 7.1 - 0.55 * k, str(k + 1), ink)
        say(c, 11.9, 7.1 - 0.55 * k, str(2 ** k), ink)
    c.segment((9.3, 3.95), (12.8, 3.95), color="light", width=0.8)
    say(c, 9.9, 3.55, "all")
    say(c, 11.9, 3.55, str(2 ** TIERS - 1))
    c.segment((9.2, 2.6), (9.7, 2.6), color=GREY, width=1.9)
    say(c, 9.9, 2.6, "a chain of about 13 units", GREY, "right")
    c.circle((9.45, 2.0), 0.08, color="white", width=0.4, fill=CENTRE)
    say(c, 9.9, 2.0, "an outer end", CENTRE, "right")
    c.circle((9.45, 1.4), 0.2, color="white", width=0.8, fill=OTHER)
    say(c, 9.9, 1.4, "the protein in the middle", OTHER, "right")
