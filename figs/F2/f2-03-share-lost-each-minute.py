"""F2, Chapter 3, fig:eha-share-lost. 100 molecules of a vapour in a room, after 0, 1, 2 and 3 air changes. Simulated, with a fixed seed.

An air change is cut into 100 steps. In each step every molecule that is left goes out with the chance 1/100, wherever it is: this is what "well mixed" means. The seed gives a run near the mean of 37, 14 and 5.
"""

import math
import random

from _f2_03 import LIQUID, STEEL

from chb.figlib import FULL, figure, tint

STEPS = 100


def run(seed):
    rng = random.Random(seed)
    left, counts, places = 100, [100], []
    for _ in range(3):
        for _ in range(STEPS):
            left -= sum(rng.random() < 1 / STEPS for _ in range(left))
        counts.append(left)
    for n in counts:
        out = []
        while len(out) < n:
            p = (rng.uniform(0.15, 2.85), rng.uniform(0.15, 2.85))
            if all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 > 0.2 ** 2 for q in out):
                out.append(p)
        places.append(out)
    return counts, places


COUNTS, PLACES = run(3)
WANT = [100 * math.exp(-k) for k in range(4)]
for n, w in zip(COUNTS[1:], WANT[1:], strict=True):
    assert abs(n - w) < 2 * math.sqrt(w * (1 - w / 100))


@figure("f2-03-share-lost-each-minute", size=(FULL, 1.75), kind="particles",
        alt=f"Four equal rooms with dots. At first there are {COUNTS[0]} dots, after one air change {COUNTS[1]}, after two {COUNTS[2]} and after three {COUNTS[3]}. "
            "The dots are spread over the whole room each time.")
def share(c):
    c.view(0, 13.4, 0, 4.42)
    for i, (n, dots) in enumerate(zip(COUNTS, PLACES, strict=True)):
        x = 0.1 + 3.4 * i
        c.polygon([(x, 0.75), (x + 3.0, 0.75), (x + 3.0, 3.75), (x, 3.75)], fill=tint(STEEL, 0.94), color="ink", width=1.0)
        for u, v in dots:
            c.circle((x + u, 0.75 + v), 0.07, fill=LIQUID, color=None)
        c.text((x + 1.5, 3.8), str(n), pos="above", gap=2, color=LIQUID)
        c.text((x + 1.5, 0.7), ("at first", "1 air change", "2 air changes", "3 air changes")[i], pos="below", gap=3)
        if i:
            c.segment((x - 0.36, 2.25), (x - 0.06, 2.25), width=0.9, arrow="->")
