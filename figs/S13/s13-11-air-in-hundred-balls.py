"""S13, Chapter 11, fig:fam-air-in-hundred-balls. One hundred particles of dry air, counted."""

from _s13 import page
from _s13_11 import ball, pair

from chb.figlib import FULL, figure

COUNT = {"N": 78, "O": 21, "Ar": 1}
assert [round(v) for v in (78.084, 20.948, 0.934)] == list(COUNT.values()) and sum(COUNT.values()) == 100
ORDER = sorted(range(100), key=lambda k: (k * 0.618034) % 1)
KIND = ["N"] * 100
for _n, _k in enumerate(ORDER[:21]):
    KIND[_k] = "O"
KIND[ORDER[60]] = "Ar"
assert {s: KIND.count(s) for s in COUNT} == COUNT


@figure("s13-11-air-in-hundred-balls", size=(FULL, 3.1), kind="particles",
        alt="A box with one hundred particles in ten columns and ten rows. Seventy-eight are pairs of nitrogen atoms, twenty-one are pairs of oxygen atoms, and "
            "one is a single argon atom. A key beside the box gives the same three counts.")
def hundred(c):
    page(c, FULL, 3.1)
    c.rounded_rect(0.2, 0.25, 9.5, 7.6, 0.1, color="ink", width=1.0)
    for k, s in enumerate(KIND):
        i, j = k % 10, k // 10
        x, y = 0.72 + 0.92 * i + 0.05 * ((k * 7) % 3 - 1), 0.68 + 0.72 * j + 0.04 * ((k * 5) % 3 - 1)
        if s == "Ar":
            c.circle((x, y), 0.36, color="ink", width=1.4)
            ball(c, x, y, "Ar", 0.27)
        else:
            pair(c, x, y, s, 0.19, turn=(k * 47) % 180, size="tiny")
    for s, y, a, b in (("N", 5.9, "78 pairs", "nitrogen"), ("O", 4.1, "21 pairs", "oxygen"), ("Ar", 2.3, "1 single atom", "argon")):
        if s == "Ar":
            ball(c, 10.4, y, "Ar", 0.32)
        else:
            pair(c, 10.4, y, s, 0.32)
        c.text((11.1, y + 0.22), a, pos="right", gap=0)
        c.text((11.1, y - 0.24), b, pos="right", gap=0, color="mutedtext")
