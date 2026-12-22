"""F1, Chapter 2, fig:lgs-dilution-row. Glasses of sugar water, each a tenth of the one before, and the molecules in a drop."""

import math
import random

from _f1_02 import BROWN, IN_DROP

from chb.figlib import FULL, figure, tint

STEPS = (0, 1, 2, 17, 18, 19, 20)
_rng = random.Random(7)


def spots(n):
    """n places in the unit circle, at a distance from each other, always the same."""
    out = []
    while len(out) < n:
        a, r = _rng.uniform(0, 2 * math.pi), 0.83 * math.sqrt(_rng.random())
        p = (r * math.cos(a), r * math.sin(a))
        if all(math.dist(p, q) > 0.24 for q in out):
            out.append(p)
    return out


@figure("f1-02-dilution-row", size=(FULL, 2.35), kind="drawing",
        alt="A row of glasses with a drop below each. After 0, 1 and 2 steps a drop holds 3 times ten to the 19, 18 and 17 sugar "
            "molecules. Then comes a gap. After 17 steps the drop holds 300 molecules, after 18 it holds 30, after 19 it "
            "holds 3, and after 20 steps 0.3 on average, so the drop in the picture is empty.")
def dilution_row(c):
    for i, n in enumerate(STEPS):
        x = 2.75 * i + (1.5 if i > 2 else 0)
        c.polygon([(x - 0.75, 5.4), (x + 0.75, 5.4), (x + 0.82, 7.0), (x - 0.82, 7.0)], fill=tint(BROWN, min(0.96, 0.35 + 0.15 * n)),
                  color="none", width=0)
        c.path([(x - 0.9, 7.7), (x - 0.75, 5.4), (x + 0.75, 5.4), (x + 0.9, 7.7)], width=1.1)
        c.text((x, 8.4), str(n), pos="center")
        if i not in (2, 6):
            c.arrow((x + 0.95, 7.95), (x + 1.8, 7.95), color="muted", width=0.9)
        c.circle((x, 3.4), 1.0, fill=tint(BROWN, 0.5) if n < 3 else tint("#7DB7DE", 0.8), color="ink", width=0.8)
        c.construction((x, 5.2), (x, 4.5))
        left = IN_DROP / 10 ** n
        if n >= 17:
            count = round(left) if n < 20 else 0
            count = {17: 300, 18: 30, 19: 3, 20: 0}[n] if n < 20 else count
            assert n == 20 or abs(left / count - 1) < 0.01
            for p in spots(30 if n == 18 else count) if n in (18, 19) else ():
                c.circle((x + p[0], 3.4 + p[1]), 0.1, fill=BROWN, color="none", width=0)
            if n == 17:
                for k in range(300):
                    r, a = 0.93 * math.sqrt((k + 0.5) / 300), k * 2.39996
                    c.circle((x + r * math.cos(a), 3.4 + r * math.sin(a)), 0.028, fill=BROWN, color="none", width=0)
        words = {0: r"3 \times 10^{19}", 1: r"3 \times 10^{18}", 2: r"3 \times 10^{17}", 17: "300", 18: "30", 19: "3", 20: "0.3"}[n]
        c.label((x, 1.65), words, pos="center")
    c.text((6.95, 6.5), r"\ldots", pos="center")
    c.text((-1.2, 8.4), "steps", pos="left", gap=0)
    c.text((-1.2, 3.75), "one", pos="left", gap=0)
    c.text((-1.2, 3.05), "drop", pos="left", gap=0)
    c.text((16.5 + 1.5, 0.85), "on average", pos="center")
