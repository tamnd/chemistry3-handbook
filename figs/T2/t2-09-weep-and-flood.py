"""T2, Chapter 9, fig:dst-weep-and-flood. Two trays with too little vapour, with enough, and with too much."""

import random

from _t2_09 import BACK, FULL, LIQUID, MARK, VAPOUR, WATER, cross, hook, page, tint, words

from chb.figlib import figure


@figure("t2-09-weep-and-flood", size=(FULL, 3.3), kind="drawing",
        alt="Three towers with two trays each. With little vapour drops rain through the holes and hardly any liquid lies on the plate. With "
            "enough vapour a layer of froth lies on each plate and the channel is half full. With too much vapour froth fills the room up "
            "to the next plate and the channel is full to the top.")
def views(c):
    page(c, FULL, 3.3)
    rng = random.Random(5)
    for k, (name, froth, chan, thick, n) in enumerate((("too little", 0.10, 0.12, 0.9, 0), ("enough", 0.75, 0.75, 1.9, 34), ("too much", 2.2, 2.25, 3.6, 105))):
        a = 0.6 + 4.3 * k
        b = a + 3.5
        for x in (a, b):
            c.segment((x, 1.4), (x, 7.0), color="ink", width=1.6)
        words(c, (a + b) / 2, 7.75, f"{name} vapour" if k != 1 else "enough vapour")
        for j, y in enumerate((2.1, 4.5)):
            right = j == 0
            p, q = (a, b - 0.55) if right else (a + 0.55, b)
            foot = a + 0.55 if right else p
            d = (q - foot) / 11
            c.segment((p, y), (foot, y), color="ink", width=2.4, layer=MARK)
            for i in range(11):
                c.segment((foot + d * i, y), (foot + d * (i + 0.64), y), color="ink", width=2.4, layer=MARK)
            e = q if right else p
            c.segment((e, y + 0.4), (e, y - 1.75 if j else 1.4), color="ink", width=1.4, layer=MARK)
            c.polygon([(p, y + 0.04), (q, y + 0.04), (q, y + 0.04 + min(froth, 0.4)), (p, y + 0.04 + min(froth, 0.4))], fill=tint(LIQUID, 0.55), color=None,
                      width=0, layer=BACK)
            if froth > 0.4:
                c.polygon([(p, y + 0.42), (q, y + 0.42), (q, y + froth), (p, y + froth)], fill=tint(LIQUID, 0.82), color=None, width=0, layer=BACK)
            seen, start = [], a + 0.62 if right else p + 0.15             # no holes under the channel
            while len(seen) < n:
                o, r = (rng.uniform(start, q - 0.15), rng.uniform(y + 0.2, y + froth - 0.1)), rng.uniform(0.07, 0.12)
                if all((o[0] - u[0]) ** 2 + (o[1] - u[1]) ** 2 > (0.8 * (r + s)) ** 2 for u, s in seen):
                    seen.append((o, r))
                    c.circle(o, r, fill="#FFFFFF", color=WATER, width=0.6)
            if k == 0:
                for i in range(18):
                    c.circle((foot + 0.18 + (q - foot - 0.36) * (i % 9) / 8, y - 0.3 - 0.42 * (i // 9) - 0.2 * rng.random()), 0.05, fill=LIQUID, color=LIQUID, width=0.3)
        # the channel between the two trays: it stands on the left wall
        c.polygon([(a, 2.14), (a + 0.55, 2.14), (a + 0.55, 2.14 + chan), (a, 2.14 + chan)], fill=tint(LIQUID, 0.35), color=None, width=0, layer=BACK)
        for i in range(3):
            c.arrow((a + 1.05 + 0.75 * i, 1.0), (a + 1.05 + 0.75 * i, 1.75), color=VAPOUR, width=thick)
        words(c, (a + b) / 2, 0.45, ("the tray weeps", "the tray works", "the tower floods")[k])
        if k == 1:
            hook(c, b + 0.25, 7.75)
        else:
            cross(c, b + 0.25, 7.75, r=0.13)
