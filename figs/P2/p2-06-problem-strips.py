"""P2, Chapter 6, fig:fas-problem-strips. For a problem: three reactions in boxes at equal times; which order has each?"""

from _p2_06 import MARK, cells

from chb.figlib import FULL, figure

START, STEP, TIMES = 24, 5, 4                          # discs at the start, min from box to box, boxes in a row
LAWS = {"a": lambda n: START / 2 ** n,                 # order one: every step takes one half
        "b": lambda n: START / (1 + n),                # order two: 1/c grows by the same amount in each step
        "c": lambda n: START - 8 * n}                  # order zero: every step takes the same number
ROWS = {name: [int(law(n)) for n in range(TIMES)] for name, law in LAWS.items()}
assert ROWS == {"a": [24, 12, 6, 3], "b": [24, 12, 8, 6], "c": [24, 16, 8, 0]}

W, H = 5.6, 3.7                                        # a box


@figure("p2-06-problem-strips", size=(FULL, 2.9), kind="particles",
        alt="Three rows of four boxes at 0, 5, 10 and 15 minutes. Row a has 24, 12, 6 and 3 discs. Row b has 24, 12, 8 "
            "and 6. Row c has 24, 16, 8 and none.")
def problem_strips(c):
    for i in range(TIMES):
        c.text((1.8 + i * (W + 0.8) + W / 2, 13.4), f"{STEP * i} min")
    for j, (name, counts) in enumerate(ROWS.items()):
        y = 8.8 - j * (H + 0.6)
        c.text((0.6, y + H / 2), name)
        for i, n in enumerate(counts):
            x = 1.8 + i * (W + 0.8)
            c.path([(x, y), (x + W, y), (x + W, y + H), (x, y + H)], closed=True, color="muted", width=0.7)
            for p in cells(x + 0.1, y + 0.1, x + W - 0.1, y + H - 0.1, 6, 4, 3)[:n]:
                c.circle(p, 0.25, color=MARK, fill=MARK, width=0.5)
    c.view(0, 27.2, 0, 14)
