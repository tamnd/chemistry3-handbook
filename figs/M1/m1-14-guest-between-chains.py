"""M1, Chapter 14: stiff chains, chains with guests, and chains whose guests have left."""

import math

from _m1_14 import TWO, arrow, page, panel, tint, words, worm

from chb.figlib import FULL, figure

H = 2.5


@figure("m1-14-guest-between-chains", size=(FULL, H), aspect="auto", kind="particles",
        alt="Three panels with five chains each. Left: straight chains close together with small plus and minus signs between them. Middle: "
             "wavy chains farther apart with many small open circles between them. Right: the chains lie close again, a few circles are "
             "left, and some circles are outside with arrows.")
def guests(c):
    page(c, FULL, H)
    places = [(0.35 + 0.42 * k, -0.02) for k in range(9)]
    for k, t in enumerate(("stiff", "soft", "stiff again, years later")):
        x = 0.2 + 4.45 * k
        panel(c, x, 0.75, x + 4.15, 5.3, k=0.97)
        words(c, x + 2.07, 5.75, t)
    for k, (gap, low) in enumerate(((0.55, 1.6), (0.86, 1.25), (0.62, 1.35))):
        x = 0.2 + 4.45 * k
        for j in range(5):
            y = low + gap * j
            if k == 1:
                worm(c, x + 0.25, x + 3.9, y, seed=j + 5, rise=0.2, width=1.8)
            else:
                worm(c, x + 0.25, x + 3.9, y, seed=j + 5, rise=0.05, width=1.8)
            if j < 4 and k == 0:
                for i in range(4):
                    words(c, x + 0.75 + 0.85 * i + (0.3 if j % 2 else 0), y + gap / 2, "$+\\,-$" if (i + j) % 2 else "$-\\,+$", "mutedtext")
            if j < 4 and k == 1:
                for i in range(8):
                    c.circle((x + 0.45 + 0.46 * i, y + gap / 2 + 0.09 * math.sin(2.3 * i + j)), 0.13, fill=tint(TWO, 0.75), color=TWO, width=1.1)
            if j < 4 and k == 2:
                for i in ((1, 5), (3,), (6,), (0, 4))[j]:
                    c.circle((x + 0.45 + 0.46 * i, y + gap / 2), 0.13, fill=tint(TWO, 0.75), color=TWO, width=1.1)
    for i, y in enumerate((4.35, 4.85, 4.5)):
        p = (9.9 + 1.25 * i, y)
        c.circle(p, 0.13, fill=tint(TWO, 0.75), color=TWO, width=1.1)
        arrow(c, (p[0] + 0.2, p[1] + 0.02), (p[0] + 0.65, p[1] + 0.2), TWO, 0.9)
    worm(c, 2.6, 3.6, 0.3, seed=5, rise=0.05, width=1.8)
    words(c, 3.8, 0.3, "chain", "ink", "right")
    c.circle((6.2, 0.3), 0.13, fill=tint(TWO, 0.75), color=TWO, width=1.1)
    words(c, 6.5, 0.3, "guest, the plasticizer", "ink", "right")
