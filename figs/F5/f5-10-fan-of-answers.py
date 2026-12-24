"""F5, Chapter 10: fifty runs with fifty seeds come together like the ribs of a fan."""

import math

from _f5_10 import CHOSEN, LOST, Dice, Frame, page, says

from chb.figlib import FULL, figure

SPREAD = 4 * math.sqrt(math.pi / 4 * (1 - math.pi / 4))


@figure("f5-10-fan-of-answers", size=(FULL, 2.8), kind="graph",
        alt="Fifty thin lines, one for each seed, show the answer for pi while points are added from 50 to 6400. On the left they lie far apart, between 2.6 and "
            "3.7, and to the right they come together at 3.14. A shaded band, which becomes narrow in the same way, holds about two thirds of them. "
            "One line, the one with the seed 10, is thick.")
def fan(c):
    page(c, FULL, 2.8)
    low, high = math.log2(50), math.log2(6400)
    marks = (50, 100, 200, 400, 800, 1600, 3200, 6400)
    f = Frame(c, (1.15, 1.05, 13.2, 6.3), (low, high), (2.6, 3.7), [math.log2(n) for n in marks], (2.6, 2.8, 3.0, 3.2, 3.4, 3.6), xlabel="points", ylabel="answer",
              xnames=[str(n) for n in marks], ynames=("2.6", "2.8", "3.0", "3.2", "3.4", "3.6"))
    ns = [50 * 2**(i / 10) for i in range(71)]
    band = [f(math.log2(n), math.pi + SPREAD / math.sqrt(n)) for n in ns] + [f(math.log2(n), math.pi - SPREAD / math.sqrt(n)) for n in reversed(ns)]
    c.polygon(band, color="#F2D3B0", width=0.4, fill="#FBEBD8")
    stops, inside = [round(n) for n in ns], {n: 0 for n in marks}
    for seed in (*range(11, 61), 10):
        dice, hits, n, line = Dice(seed), 0, 0, []
        for stop in stops:
            while n < stop:
                hits += dice.next()**2 + dice.next()**2 < 1
                n += 1
            answer = 4 * hits / n
            line.append((math.log2(n), min(max(answer, 2.6), 3.7)))
            if seed != 10 and n in inside:
                inside[n] += abs(answer - math.pi) < SPREAD / math.sqrt(n)
        f.line(line, color=CHOSEN if seed == 10 else "#94A3B8", width=1.7 if seed == 10 else 0.45)
    assert all(26 <= k <= 41 for k in inside.values()), inside
    f.line([(low, math.pi), (high, math.pi)], color="ink", width=0.8, dash="dashed")
    says(c, 7.2, 5.95, "band: one scatter on each side", color=LOST)
    says(c, 7.2, 5.45, "thick line: seed 10", color=CHOSEN)
    says(c, 7.2, 1.55, "dashed: the true value 3.1416")
