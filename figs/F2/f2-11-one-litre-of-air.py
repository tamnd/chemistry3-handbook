"""F2, Chapter 11, fig:air-one-litre. One hundred molecules of dry air in their true proportion, and the water that comes on top."""

import random

from _f2_11 import dot, litre, tint

from chb.figlib import FULL, figure

COUNT = {"N2": 78, "O2": 21, "Ar": 1}
assert sum(COUNT.values()) == 100
OXYGEN_MMOL, WATER_MMOL = litre()
assert round(OXYGEN_MMOL, 1) == 8.4 and round(WATER_MMOL, 2) == 0.64
assert 1 < 100 * WATER_MMOL / (OXYGEN_MMOL / 0.2095) < 2


@figure("f2-11-one-litre-of-air", size=(FULL, 2.55), kind="particles",
        alt="A square with one hundred molecules: 78 of nitrogen, 21 of oxygen, spread among them, and 1 of argon. Beside it the counts, and the words: at half humidity one or two "
            "molecules of water come on top.")
def air(c):
    c.view(0, 13.4, 0, 6.45)
    rnd = random.Random(5)
    kinds = [k for k, n in COUNT.items() for _ in range(n)]
    rnd.shuffle(kinds)
    c.path([(0.2, 0.1), (6.5, 0.1), (6.5, 6.35), (0.2, 6.35)], closed=True, fill=tint("#8FA9B8", 0.93), color="ink", width=0.9)
    for n, k in enumerate(kinds):
        dot(c, (0.53 + 0.625 * (n % 10) + rnd.uniform(-0.06, 0.06), 0.42 + 0.618 * (n // 10) + rnd.uniform(-0.06, 0.06)), k)
    for y, kind, words in ((5.5, "N2", "78 nitrogen"), (4.6, "O2", "21 oxygen"), (3.7, "Ar", "1 argon")):
        dot(c, (7.4, y), kind, r=0.18)
        c.text((7.95, y), words, pos="right", gap=0)
    c.segment((7.1, 3.0), (13.0, 3.0), color="light", width=0.6)
    dot(c, (7.4, 2.3), "H2O", r=0.18)
    c.text((7.95, 2.5), "on top, at half humidity:", pos="right", gap=0)
    c.text((7.95, 2.05), "1 or 2 water", pos="right", gap=0)
    c.text((7.95, 1.1), "Carbon dioxide: 1 in 2400,", pos="right", gap=0)
    c.text((7.95, 0.65), "too few for this picture", pos="right", gap=0)
