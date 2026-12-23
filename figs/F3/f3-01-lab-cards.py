"""F3, Chapter 1, fig:val-lab-cards. How the sheet of the lab mixes the class: 95 results, a random number beside each, sorted, and cut into fours."""

import random

from _f3_01 import CLASS, LATER, MEAN, READ

from chb.figlib import FULL, figure

ROWS = [(s, v) for s, row in CLASS.items() for v in row if v != 0.0466]
_g = random.Random(5)
SHEET = [(s, v, _g.random()) for s, v in ROWS]
MIXED = sorted(SHEET, key=lambda r: r[2])
GROUPS = [MIXED[k:k + 4] for k in range(0, 95, 4)]
assert len(SHEET) == 95 and len(GROUPS) == 24 and [len(g) for g in GROUPS] == [4] * 23 + [3]
assert len({f"{r:.4f}" for _, _, r in SHEET}) == 95           # the printed random numbers are all different
assert len({s for s, _, _ in GROUPS[0]}) == 4


@figure("f3-01-lab-cards", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="Two tables. In the left one the results stand in the order of the students, four of A, four of B and at the end three rows of the last "
            "student, each with a random number. In the right one the rows are sorted by the random number, and the letters are mixed. A frame "
            "holds the first four rows, the next frame four more, and the last frame holds three rows.")
def lab_cards(c):
    c.view(0, 381.6, 0, 216)
    h, top = 13.2, 180

    def table(x, order, light):
        for dx, words in ((14, "student"), (66, "mm"), (118, "random")):
            c.text((x + dx, top + 11), words, gap=0, color="muted")
        c.segment((x - 6, top + 3), (x + 140, top + 3), width=0.7)
        spots = {}
        for i, r in enumerate(order):
            y = top - 6 - i * h - (14 if i >= 8 else 0) - (4 * (i // 4) if light else 0)
            spots[i] = y
            s, v, n = r
            c.text((x + 14, y), s, gap=0, color=READ)
            c.text((x + 66, y), f"{v:.4f}", gap=0)
            c.text((x + 118, y), f"{n:.4f}", gap=0, color=LATER)
        y = (spots[7] + spots[8]) / 2
        for d in (-4, 0, 4):
            c.point((x + 66, y + d * 0.8), color="muted", r=0.8)
        return spots

    left = table(8, SHEET[:8] + SHEET[-3:], False)
    x = 192
    right = table(x, MIXED[:8] + MIXED[-3:], True)
    for a, b, words in ((0, 3, "group 1"), (4, 7, "group 2"), (8, 10, "group 24")):
        c.polygon([(x - 6, right[b] - h / 2 - 0.5), (x + 140, right[b] - h / 2 - 0.5), (x + 140, right[a] + h / 2 + 0.2), (x - 6, right[a] + h / 2 + 0.2)],
                  color=MEAN, width=0.9, fill=None)
        c.text((x + 144, (right[a] + right[b]) / 2), words, pos="right", gap=0, color=MEAN)
    c.arrow((154, left[4]), (180, left[4]), width=1.4)
    c.text((81, 207), "as in the table", gap=0)
    c.text((x + 67, 207), "sorted by the random number, and cut", gap=0)
