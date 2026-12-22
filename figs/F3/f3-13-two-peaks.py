"""F3, Chapter 13, fig:con-two-peaks. Two noisy records with one peak each, 2.2 ms apart, and what you get when one is moved."""

import math
import random

from _f3_13 import FIXED, READ

from chb.figlib import FULL, figure

GAP = 2.2                                                                   # ms, SP-4218, page 42; the records themselves are invented
random.seed(1958)
STEP, N = 0.1, 121


def record(at):
    """An invented record of 12 ms: noise, and one peak at the time `at`."""
    noise = [random.gauss(0, 0.13) for _ in range(N)]
    smooth = [sum(noise[max(0, i - 1):i + 2]) for i in range(N)]
    return [s + 0.85 * math.exp(-(((i * STEP - at) / 0.13) ** 2)) for i, s in enumerate(smooth)]


@figure("f3-13-two-peaks", size=(FULL, 2.75), kind="drawing",
        alt="Three noisy lines against time. The first has one peak, and the second has one peak 2.2 milliseconds later. In the third line the second "
            "record has been moved to the left and added to the first, and one high peak stands out of the noise.")
def two_peaks(c):
    a, b = record(4.0), record(4.0 + GAP)
    shift = round(GAP / STEP)
    both = [(p + q) / 1.45 for p, q in zip(a, b[shift:], strict=False)]
    x0, u = 3.5, 0.8
    for k, (line, colour, words) in enumerate(((a, READ, ("one day",)), (b, READ, ("another day",)), (both, FIXED, ("the second moved", "and added")))):
        y = (5.3, 3.2, 1.35)[k]
        c.path([(x0 + u * i * STEP, y + v) for i, v in enumerate(line)], color=colour, width=0.9)
        for j, w in enumerate(words):
            c.text((0, y + 0.1 + 0.2 * (len(words) - 1) - 0.42 * j), w, pos="right", gap=0)
    p, q = x0 + u * 4.0, x0 + u * (4.0 + GAP)
    c.path([(p, 5.05), (p, 2.65)], color="muted", width=0.5, dash="dashed")
    c.path([(q, 4.95), (q, 4.2)], color="muted", width=0.5, dash="dashed")
    c.arrow((q, 4.42), (p, 4.42), color="muted", width=0.8)
    c.text((q + 0.15, 4.36), "2.2 ms", pos="right", gap=0)
    c.arrow((x0, 0.45), (x0 + 9.6, 0.45), width=0.7)
    c.text((x0 + 9.6, 0.15), "time after the pulse", pos="left", gap=0)
