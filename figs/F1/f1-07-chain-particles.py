"""F1, Chapter 7, fig:req-chain-particles. Sixty-four molecules of a chain at five times; the expected numbers, rounded."""

import math
import random

from _f1_07 import A, B, C, P1, P2, START, middle

from chb.figlib import FULL, figure, tint

TIMES = ((0, (64, 0, 0)), (5, (39, 17, 8)), (8, (29, 19, 16)), (15, (14, 15, 35)), (30, (3, 5, 56)))
for t, counts in TIMES:
    a, b = START * math.exp(-P1 * t), START * middle(t, P1, P2)
    assert counts == (round(a), round(b), round(START - a - b)) and sum(counts) == START


@figure("f1-07-chain-particles", size=(FULL, 2.15), kind="particles",
        alt="Five squares with 64 dots each. The numbers of A, B and C are 64, 0, 0 at the start; 39, 17, 8 after 5 minutes; 29, 19, 16 "
            "after 8 minutes; 14, 15, 35 after 15 minutes; 3, 5, 56 after 30 minutes.")
def chain_particles(c):
    dice = random.Random(7)
    order = dice.sample(range(START), START)              # who goes first is chance; whoever is ahead stays ahead
    for i, (t, (a, b, _)) in enumerate(TIMES):
        x0 = 4.2 * i
        c.path([(x0, 1.0), (x0 + 3.7, 1.0), (x0 + 3.7, 4.7), (x0, 4.7)], closed=True, width=0.9)
        for spot in range(START):
            rank = order[spot]                            # the first ranks are the last to leave A
            kind = 0 if rank < a else 1 if rank < a + b else 2
            p = (x0 + 0.36 + 0.426 * (spot % 8), 1.36 + 0.426 * (spot // 8))
            colour = (A, B, C)[kind]
            if kind == 0:
                c.circle(p, 0.15, width=1.0, color=colour, fill="white")
            elif kind == 1:
                c.circle(p, 0.17, width=0.6, color=colour, fill=colour)
            else:
                c.path([(p[0] - 0.14, p[1] - 0.14), (p[0] + 0.14, p[1] - 0.14), (p[0] + 0.14, p[1] + 0.14), (p[0] - 0.14, p[1] + 0.14)],
                       closed=True, color=colour, fill=tint(colour, 0.6), width=0.7)
        c.text((x0 + 1.85, 5.15), "start" if t == 0 else f"{t} min")
        for j, (n, colour) in enumerate(((a, A), (b, B), (START - a - b, C))):
            c.text((x0 + 0.55 + 1.3 * j, 0.4), f"{'ABC'[j]} {n}", color=colour, size="footnotesize")
    c.view(-0.1, 20.6, 0, 5.6)
