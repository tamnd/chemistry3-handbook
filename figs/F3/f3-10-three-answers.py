"""F3, Chapter 10, fig:odd-three-answers. The scatter of three answers from three readings, without and with mishaps."""

import math
import random

from _f3_10 import FAR, MID, READ

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

# (honest, one run in 20 shifted by 5), from 10^6 simulated sets each. The honest ones for the pair and for all three are also in
# Lieblein 1952, Table 1b: 0.7986 and 0.5774. The mean of all has an exact value for the second case too: sqrt((1 + 0.05*25)/3).
ANSWERS = {"mean of all three": (0.577, 0.866, READ), "mean of the closest two": (0.798, 0.884, FAR), "median": (0.670, 0.773, MID)}
assert abs(ANSWERS["mean of all three"][1] - math.sqrt((1 + 0.05 * 25) / 3)) < 0.0005


def trial(sets, share):
    """The same with fewer sets, to guard the numbers."""
    draw, sq = random.Random(10), [0.0, 0.0, 0.0]
    for _ in range(sets):
        a, b, d = sorted(draw.gauss(0, 1) + (draw.choice((-5, 5)) if draw.random() < share else 0) for _ in range(3))
        for k, v in enumerate(((a + b + d) / 3, (a + b) / 2 if b - a < d - b else (b + d) / 2, b)):
            sq[k] += v * v / sets
    return [math.sqrt(q) for q in sq]


for _i, _p in enumerate((0, 0.05)):
    assert all(abs(got - row[_i]) < 0.02 for got, row in zip(trial(40000, _p), ANSWERS.values(), strict=True))


@figure("f3-10-three-answers", size=(WIDE, 2.7), kind="graph", aspect="auto",
        alt="Three lines from left, all readings honest, to right, one run in 20 goes wrong. The mean of all three climbs steeply from 0.58 to "
            "0.87. The mean of the closest two goes from 0.80 to 0.88. The median goes from 0.67 to 0.77 and is the lowest on the right.")
def three_answers(c):
    f = ph.Frame(c, (0, 1), (0.5, 0.95), box=(0, 0, 6.2, 6.2))
    for t in (0, 1):
        c.segment(f(t, 0.5), f(t, 0.95), color="muted", width=0.6)
    for t in (0.5, 0.6, 0.7, 0.8, 0.9):
        c.tick(f(0, t), direction=(1, 0))
        c.label(f(0, t), f"{t:.1f}", pos="left", size="footnotesize", tick=True)
    for words, (a, b, colour) in ANSWERS.items():
        c.segment(f(0, a), f(1, b), color=colour, width=1.4)
        c.point(f(0, a), color=colour, r=2.6)
        c.point(f(1, b), color=colour, r=2.6)
        lift = {"mean of all three": -0.013, "mean of the closest two": 0.014}.get(words, 0)
        c.text(f(1.03, b + lift), f"{b:.2f} {words}", pos="right", color=colour, gap=0)
        c.text(f(0.1, a + (0.032 if colour == FAR else -0.01)), f"{a:.2f}", pos="center", color=colour, gap=0)
    c.text(f(0, 0.465), "all honest", pos="center", gap=0)
    c.text(f(1, 0.465), "1 run in 20 goes wrong", pos="center", gap=0)
    c.text(f(0, 0.985), "scatter around the truth", pos="center", gap=0)
