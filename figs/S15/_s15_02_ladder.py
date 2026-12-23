"""The ladder of powers of ten of the problem with four amounts, empty and filled in."""

from _s15 import MARK, page, powers
from _s15_02 import N_A, words

from chb.figlib import FULL

AMOUNTS = {"A": (3.0 * N_A, "1.8 × 10²⁴"), "B": (0.0020 * N_A, "1.2 × 10²¹"), "C": (5.0e-6 * N_A, "3.0 × 10¹⁸"), "D": (12, "12")}
assert [f"{v:.1e}" for v, _ in AMOUNTS.values()] == ["1.8e+24", "1.2e+21", "3.0e+18", "1.2e+01"]


def ladder(c, height, filled):
    page(c, FULL, height)
    y = 1.35
    at = powers(c, 0.4, 12.7, y, 0, 25, every=5)
    if filled:
        for k, (name, (value, t)) in enumerate(AMOUNTS.items()):
            x, high = at(value), (2.2, 1.35, 2.2, 1.35)[k]
            c.circle((x, y), 0.1, color=MARK, fill=MARK, width=0.4)
            c.segment((x, y + 0.1), (x, y + high - 0.25), color=MARK, width=0.7)
            words(c, max(min(x, 12.3), 0.8), y + high + 0.42, [name, t], pos="center", color=MARK)
    c.text((6.7, 0.25), r"\strut number of things", pos="center")
