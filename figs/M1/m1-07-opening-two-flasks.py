"""M1, Chapter 7: opening two flasks."""

import itertools
import random

from _m1_07 import GREY, MARK, ONE, page, words

from chb.figlib import FULL, figure


H = 2.75


@figure("m1-07-opening-two-flasks", size=(FULL, H), aspect="auto", kind="particles",
        alt="Two boxes with 1800 small circles each. In the left box 18 pairs of blue dots lie anywhere among the open circles. In the right box 18 links "
            "sit in one blue chain that winds through the open circles, and all other circles are single.")
def opening(c):
    page(c, FULL, H)
    wide, high, step = 60, 30, 0.1055
    dice = random.Random(4)
    for x0, title, sub in ((0.2, "18 links, 18 pairs", "step growth"), (7.05, "18 links, one chain", "chain growth")):
        x1, y1 = x0 + 6.33, 0.95 + 3.17
        y1 = 0.95 + high * 1.42 * step
        c.rounded_rect(x0, 0.95, x1, y1, 0.1, color="ink", width=1.0)
        at = {(i, j): (x0 + (i + 0.5) * step, 0.95 + (j + 0.5) * 1.42 * step) for i in range(wide) for j in range(high)}
        if sub == "step growth":
            used, joined = set(), []
            while len(joined) < 18:
                p = (dice.randrange(1, wide - 2), dice.randrange(1, high - 1))
                q = (p[0] + 1, p[1]) if dice.random() < 0.5 else (p[0], p[1] + 1)
                near = {(a[0] + i, a[1] + j) for a in (p, q) for i in (-1, 0, 1) for j in (-1, 0, 1)}
                if q[1] < high - 1 and not near & used:
                    joined.append((p, q))
                    used |= {p, q}
        else:
            path = [(20, 12)]
            for d in "rruurrrddrruurrrur":
                a, b = path[-1]
                path.append((a + (d == "r"), b + (d == "u") - (d == "d")))
            joined = list(itertools.pairwise(path))
            used = set(path)
            assert len(joined) == 18 and len(used) == 19
        for p, q in at.items():
            if p not in used:
                c.circle(q, 0.028, n=10, fill="white", color=GREY, width=0.45)
        for p, q in joined:
            c.segment(at[p], at[q], color=ONE, width=2.4, layer=MARK)
        for p in used:
            c.circle(at[p], 0.055, n=16, fill=ONE, color=ONE, width=0.4, layer=MARK)
        words(c, (x0 + x1) / 2, y1 + 0.4, title)
        words(c, (x0 + x1) / 2, 0.45, sub, "mutedtext")
