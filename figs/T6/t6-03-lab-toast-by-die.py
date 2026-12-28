"""T6, Chapter 3, fig:sel-lab-toast-by-die. The sheet of the die lab after round 2 of the printed game: 22 empty boxes, 36 with a ring and 2 filled."""

import random

from _t6 import A, B, FILL, GREY, MARK, page, rect, says, words
from _t6_03 import COAL

from chb.figlib import FULL, figure

def play(seed, rounds=2, n=60):
    """The state of each box: 0 bread, 1 toast, 2 coal. The toast is thrown for first."""
    g = random.Random(seed)
    boxes = [0] * n
    for _ in range(rounds):
        old = list(boxes)
        for i in range(n):
            if old[i] == 1 and g.randint(1, 6) == 6:
                boxes[i] = 2
        for i in range(n):
            if old[i] == 0 and g.randint(1, 6) <= 3:
                boxes[i] = 1
    return boxes


GAME = play(2026)
assert [GAME.count(k) for k in range(3)] == [22, 36, 2]


@figure("t6-03-lab-toast-by-die", size=(FULL, 2.9), kind="drawing",
        alt="Sixty boxes in twelve columns of five. 22 are empty, 36 have a ring and 2 are filled. Below, a key: empty is bread, "
            "22. Ring is toast, 36. Filled is coal, 2. An arrow from bread to toast says 1, 2 or 3. An arrow from toast to coal "
            "says 6.")
def views(c):
    page(c, FULL, 2.9)
    def box(x, y, state, w=0.62):
        rect(c, x - w / 2, y - w / 2, x + w / 2, y + w / 2, colour=GREY, width=1.0, fill=COAL if state == 2 else "#ffffff", layer=FILL)
        if state == 1:
            c.circle((x, y), 0.19, color=B, width=2.0, fill="#ffffff", layer=MARK)


    for i, state in enumerate(GAME):
        box(2.65 + 0.74 * (i // 5), 6.75 - 0.74 * (i % 5), state)
    for x, state, name, ink in ((1.6, 0, "bread: 22", A), (6.1, 1, "toast: 36", B), (10.6, 2, "coal: 2", COAL)):
        box(x, 1.55, state)
        words(c, x + 0.5, 1.55, name, pos="right", colour=ink)
    for x, t in ((3.95, "1, 2, 3"), (8.45, "6")):
        c.arrow((x, 1.55), (x + 1.6, 1.55), width=1.6)
        words(c, x + 0.75, 2.05, t)
    says(c, 13.2, 0.4, "simulated game, after round 2")
