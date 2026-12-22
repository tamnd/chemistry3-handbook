"""F1, Chapter 11, fig:cha-quanta-shuffle. One hundred places with one packet each, and what is left of this after many passes."""

import random

from _f1_11 import HEAVY, LIGHT
from _f1_11d import HUNDRED, pass_on

from chb.figlib import FULL, figure, tint

SEED = 3


@figure("f1-11-quanta-shuffle", size=(FULL, 2.6), kind="particles",
        alt="Three squares of 10 by 10 places with numbers. At the start each place has 1 packet. After 100 passes about a third of the places are empty and "
            "the fullest has 5. After 10,000 passes about half are empty, a quarter have 1, and a few have 4 to 7.")
def quanta_shuffle(c):
    rng, places = random.Random(SEED), [1] * 100
    test, seen = [1] * 100, [0] * 200                                      # the long run against the exact count
    other = random.Random(8)
    pass_on(other, test, 5000)
    for _ in range(3000):
        for n in pass_on(other, test, 60):
            seen[n] += 1
    assert all(abs(seen[j] / 300000 - HUNDRED[j]) < 0.006 for j in range(5))
    for i, (steps, words) in enumerate(((0, "at the start"), (100, "after 100 passes"), (9900, "after 10,000 passes"))):
        pass_on(rng, places, steps)
        assert sum(places) == 100
        x0 = 5.0 * i
        for k, n in enumerate(places):
            x, y = x0 + 0.42 * (k % 10), 0.42 * (k // 10)
            fill = "white" if n == 0 else tint(HEAVY, max(0.0, 0.8 - 0.16 * (n - 1)))
            c.polygon([(x, y), (x + 0.42, y), (x + 0.42, y + 0.42), (x, y + 0.42)], fill=fill, color=tint(LIGHT, 0.4), width=0.4)
            if n:
                c.text((x + 0.21, y + 0.21), str(n), pos="center", size="scriptsize", color="white" if n > 3 else "ink")
        c.text((x0 + 2.1, 4.55), words, pos="center")
        c.text((x0 + 2.1, -0.38), f"{places.count(0)} empty, the most is {max(places)}", pos="center", color=HEAVY)
    
