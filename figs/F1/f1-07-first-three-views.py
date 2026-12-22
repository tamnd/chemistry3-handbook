"""F1, Chapter 7, fig:req-first-three-views. A bottle with technetium in three views; the 64 nuclei are a simulated run."""

import math
import random

from _f1_07 import B, HALF_TC, K2

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch
from chb.figlib import physics as ph

WATER = "#7FA6BF"


def counts(seed, n=64, steps=4):
    """Which nuclei are left after each half-life: each one has the chance 1/2 in each step."""
    dice, alive, out = random.Random(seed), [True] * n, []
    for _ in range(steps):
        out.append(list(alive))
        alive = [a and dice.random() < 0.5 for a in alive]
    return out


RUN = counts(4)
LEFT = [sum(r) for r in RUN]


@figure("f1-07-first-three-views", size=(FULL, 2.6), panels=3, kind="three-views",
        alt="Three views of a bottle with technetium. What you see: the same bottle with a clear liquid at eight in the morning and eighteen "
            f"hours later. What the particles do: 64 nuclei after 0, 6, 12 and 18 hours, with {LEFT[0]}, {LEFT[1]}, {LEFT[2]} and {LEFT[3]} left in one "
            "simulated run. What the symbols say: N is N0 times e to the minus k t, with its curve.")
def first_three_views(see, do, symbols):
    ch.three_views(see, do, symbols, height=10.0)
    for x, words in ((2.7, "8 o'clock"), (7.3, "18 h later")):
        see.path([(x - 1.4, 2.4), (x + 1.4, 2.4), (x + 1.4, 6.2), (x + 0.6, 7.0), (x + 0.6, 7.9), (x - 0.6, 7.9), (x - 0.6, 7.0), (x - 1.4, 6.2)],
                 closed=True, width=1.1, fill="white")
        see.path([(x - 1.36, 2.44), (x + 1.36, 2.44), (x + 1.36, 5.2), (x - 1.36, 5.2)], closed=True, color=None, fill=tint(WATER, 0.6))
        see.text((x, 1.3), words)
    see.text((5, 9.0), "a clear liquid", color="muted")
    for i, alive in enumerate(RUN):
        x0, y0 = 0.75 + 4.75 * (i % 2), 5.65 - 4.75 * (i // 2)
        for j, a in enumerate(alive):
            do.circle((x0 + 0.52 * (j % 8), y0 + 0.42 * (j // 8)), 0.15, width=0.4, color=B if a else "light", fill=B if a else "white")
        do.text((x0 + 1.82, y0 + 3.65), f"{6 * i} h: {LEFT[i]} left" if i else "start: 64")
    symbols.label((5, 8.7), r"N = N_0\,\mathrm{e}^{-kt}", pos="center")
    f = ph.Frame(symbols, (0, 20), (0, 72), box=(1.6, 1.7, 9.2, 7.6))
    f.axes("", "", "", "", xticks=(0, 6, 12, 18), xticklabels=("0", "6", "12", r"18\,\mathrm{h}"), yticks=(0, 32, 64), over=0.2)
    symbols.curve(f.fn(lambda t: 64 * math.exp(-K2 * t)), color=B, width=1.4)
    symbols.points([f(i * HALF_TC, n) for i, n in enumerate(LEFT)], color="ink", r=2.6)
