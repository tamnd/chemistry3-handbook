"""M1, Chapter 10: runners start together."""

import random

from _m1_10 import ONE, TWO, page, words

from chb.figlib import FULL, figure


H = 2.9


def run(kind, seed):
    dice = random.Random(seed)
    if kind == "shot":
        return [sum(dice.random() < 0.05 for _ in range(200)) for _ in range(60)]
    return [round(dice.expovariate(0.1)) for _ in range(60)]


@figure("m1-10-runners-start-together", size=(FULL, H), aspect="auto", kind="story",
        alt="Two roads with milestones from 0 to 40 and sixty runners on each. Above, after one shot, they stand in a narrow heap round 10 miles. Below, with an open "
            "gate, they are spread from 0 to 40 miles, most of them near the gate. A dashed line at 10 shows the same mean.")
def runners(c):
    page(c, FULL, H)
    for y, kind, colour, head in ((4.2, "shot", ONE, "one shot: all begin together"), (0.85, "gate", TWO, "an open gate: each one begins and stops when he likes")):
        way_ = next(w for w in (run(kind, s) for s in range(4000)) if sum(w) == 600 and max(w) in (range(15, 19) if kind == "shot" else range(36, 41)) and (kind == "gate" or w.count(10) == max(map(w.count, w))))
        c.segment((0.5, y), (13.1, y), color="ink", width=1.2)
        for m in range(0, 41, 10):
            c.segment((0.9 + 0.3 * m, y - 0.12), (0.9 + 0.3 * m, y + 0.0), color="ink", width=1.0)
            words(c, 0.9 + 0.3 * m, y - 0.4, str(m) if m < 40 else "40 miles")
        c.segment((3.9, y), (3.9, y + (2.25 if kind == "shot" else 1.9)), color="muted", width=1.0, dash="dashed")
        for m in sorted(set(way_)):
            for j in range(way_.count(m)):
                c.circle((0.9 + 0.3 * m, y + 0.13 + 0.21 * j), 0.095, fill=colour if kind == "shot" else "white", color=colour, width=1.0)
        words(c, 13.1, y + 1.75, head, colour, "left")
