"""P2, Chapter 13, for exr:sea-three-boxes. A hundred carbon particles at three values of the pH."""

import random

from _p2_13 import BICARB, CARB, GAS, constants, shares, tint

from chb.figlib import FULL, figure

BOXES = (("A", 8.04, (1, 88, 11), 11), ("B", 6.90, (8, 91, 1), 3), ("C", 8.78, (0, 60, 40), 5))
K = constants(25.75, 35.0)
for _, ph, counts, _ in BOXES:
    assert all(abs(100 * v - n) < 0.7 for v, n in zip(shares(ph, K), counts)) and sum(counts) == 100


@figure("p2-13-problem-three-boxes", size=(FULL, 2.2), kind="particles",
        alt="Three boxes with a hundred round particles each. A: 1 blue, 88 green, 11 orange. B: 8 blue, 91 green, 1 orange. C: 60 green "
            "and 40 orange, no blue. A green particle has one dash for its charge, an orange one has two, a blue one has none.")
def problem_three_boxes(c):
    for i, (name, _, counts, seed) in enumerate(BOXES):
        x0 = 5.1 * i
        c.rounded_rect(x0, 0, x0 + 4.4, 4.4, 0.08, width=0.8)
        kinds = [col for col, n in zip((GAS, BICARB, CARB), counts) for _ in range(n)]
        random.Random(seed).shuffle(kinds)
        for k, col in enumerate(kinds):
            x, y = x0 + 0.33 + 0.415 * (k % 10), 0.33 + 0.415 * (k // 10)
            c.circle((x, y), 0.15, n=24, color=col, width=0.7, fill=col if col != BICARB else tint(col, 0.75))
            for dy in {GAS: (), BICARB: (0,), CARB: (-0.05, 0.05)}[col]:          # one dash for each minus charge
                c.segment((x - 0.075, y + dy), (x + 0.075, y + dy), color="ink" if col == BICARB else "white", width=0.9)
        c.text((x0 + 2.2, 4.75), name, pos="center")
