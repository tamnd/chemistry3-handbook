"""F3, Chapter 8, fig:two-all-signs. The mean of the ten differences for all 1024 choices of their signs."""

import itertools

from _f3_08 import GAP, SLEEP, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

TENTHS = [round(10 * v) for v in SLEEP]
SUMS = [sum(k * v for k, v in zip(way, TENTHS)) for way in itertools.product((1, -1), repeat=10)]
REAL = sum(TENTHS)
assert len(SUMS) == 1024 and REAL == 158 and sum(abs(s) >= REAL for s in SUMS) == 4 and f"{4 / 1024:.3f}" == "0.004"
STEP = 20                                         # 0.2 h in the mean, in tenths of an hour of the sum
COUNT = {}
for s in SUMS:
    k = (s + 170) // STEP
    COUNT[k] = COUNT.get(k, 0) + 1
assert sum(COUNT.values()) == 1024


@figure("f3-08-all-signs", size=(FULL, 1.9), aspect="auto", kind="graph",
        alt="A histogram of 1024 means between minus 1.6 and plus 1.6 hours. It is highest near zero and falls to both sides. The "
            "real mean of 1.58 hours is in the last bar on the right, which holds two ways.")
def all_signs(c):
    top = max(COUNT.values())
    f = ph.Frame(c, (-2.1, 2.1), (0, 1.25 * top))
    for k, n in COUNT.items():
        a = (k * STEP - 170) / 100
        c.polygon([f(a, 0), f(a + STEP / 100, 0), f(a + STEP / 100, n), f(a, n)], fill=tint(GAP, 0.45), color=GAP, width=0.4)
    c.path([f(-1.8, 0), f(1.8, 0)], width=0.8)
    for v in (-1.5, -1, -0.5, 0, 0.5, 1, 1.5):
        c.tick(f(v, 0))
        c.text(f(v, 0), f"{v:g}".replace("-", "\u2212"), pos="below", gap=3)
    c.path([f(-1.8, 0), f(-1.8, 1.15 * top)], width=0.8)
    for n in (0, 50, 100):
        c.path([f(-1.83, n), f(-1.8, n)], width=0.7)
        c.text(f(-1.83, n), str(n), pos="left", gap=3)
    c.text(f(-1.76, 1.15 * top), "ways", pos="right", gap=0)
    c.text(f(0, -0.33 * top), "mean of the ten differences, h", pos="center")
    c.arrow(f(REAL / 100, 0.42 * top), f(REAL / 100, 0.06 * top), width=1.3, color=GAP)
    c.text(f(REAL / 100, 0.63 * top), "the real", pos="center", color=GAP)
    c.text(f(REAL / 100, 0.51 * top), "signs", pos="center", color=GAP)
