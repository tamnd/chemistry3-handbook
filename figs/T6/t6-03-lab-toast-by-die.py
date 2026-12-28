"""T6, Chapter 3, fig:sel-lab-toast-by-die. The three fields of the die lab after round 2 of the printed game: 22 counters on bread, 36 on toast and 2 on coal."""

import random

from _t6 import A, B, BACK, mol, page, says, tint, words
from _t6_03 import COAL, coal

from chb.figlib import FULL, figure

def play(seed, rounds=2, n=60):
    g = random.Random(seed)
    a, b, d = n, 0, 0
    for _ in range(rounds):
        burnt = sum(g.randint(1, 6) == 6 for _ in range(b))
        done = sum(g.randint(1, 6) <= 3 for _ in range(a))
        a, b, d = a - done, b + done - burnt, d + burnt
    return a, b, d


GAME = play(2026)
assert GAME == (22, 36, 2)


@figure("t6-03-lab-toast-by-die", size=(FULL, 3.1), kind="drawing",
        alt="Three fields side by side, called bread, toast and coal, with round counters in rows of six: 22 on bread, 36 on toast "
            "and 2 on coal. An arrow from bread to toast says 1, 2 or 3. An arrow from toast to coal says 6.")
def views(c):
    page(c, FULL, 3.1)
    for x0, n, name, ink in zip((0.3, 5.0, 9.7), GAME, ("bread", "toast", "coal"), (A, B, COAL)):
        c.rounded_rect(x0, 1.0, x0 + 3.4, 5.7, 0.15, color=ink, width=1.4, fill=tint(ink, 0.93), layer=BACK)
        words(c, x0 + 1.7, 5.3, f"{name}: {n}", colour=ink)
        for i in range(n):
            x, y = x0 + 0.5 + 0.48 * (i % 6), 4.6 - 0.6 * (i // 6)
            if ink == COAL:
                coal(c, x, y, r=0.18)
            else:
                mol(c, x, y, "A" if ink == A else "B", r=0.18)
    for x, t in ((4.35, "1, 2, 3"), (9.05, "6")):
        c.path([(x - 1.6, 5.85), (x - 1.6, 6.45), (x + 1.6, 6.45), (x + 1.6, 5.85)], arrow="->", width=1.6)
        words(c, x, 6.85, t)
    words(c, 0.3, 7.4, "the throw:", pos="right", gap=0, colour="mutedtext")
    says(c, 13.2, 0.45, "simulated game, after round 2")
