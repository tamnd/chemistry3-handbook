"""P2, Chapter 9, fig:buf-partners-in-a-box. Ten and ten particles, then one acid or one base comes in."""

import random

from _p2_09 import partner

from chb.figlib import FULL, figure

BOXES = (("after an $\\mathrm{H_3O^+}$", 11, 9), ("at the start", 10, 10), ("after an $\\mathrm{OH^-}$", 9, 11))
assert all(a + b == 20 for _, a, b in BOXES)
COLS, ROWS, D = 5, 4, 1.05


@figure("p2-09-partners-in-a-box", size=(FULL, 2.15), kind="particles",
        alt="Three boxes with 20 particles each. In the middle ten molecules of the acid HA and ten ions A minus. At the "
            "left eleven HA and nine A minus, at the right nine HA and eleven A minus. The particle that has changed has a "
            "coloured edge.")
def partners_in_a_box(c):
    rnd = random.Random(9)
    cells = [(i, j) for i in range(COLS) for j in range(ROWS)]
    rnd.shuffle(cells)
    shift = {cell: (rnd.uniform(-0.13, 0.13), rnd.uniform(-0.13, 0.13)) for cell in cells}
    w, h, gap = COLS * D + 0.2, ROWS * D + 0.2, 1.7
    start = ["HA"] * 10 + ["A-"] * 10
    for k, (words, acids, _) in enumerate(BOXES):
        x0 = k * (w + gap)
        c.path([(x0, 0), (x0 + w, 0), (x0 + w, h), (x0, h)], closed=True, width=0.9, fill="#F7F9FB")
        kinds = ["HA"] * acids + ["A-"] * (20 - acids)
        for m, cell in enumerate(cells):
            dx, dy = shift[cell]
            at = (x0 + 0.1 + (cell[0] + 0.5) * D + dx, 0.1 + (cell[1] + 0.5) * D + dy)
            partner(c, at, kinds[m], r=0.3, new=kinds[m] != start[m])
        c.text((x0 + w / 2, h + 0.15), words, pos="above", gap=0)
        c.label((x0 + w / 2, -0.2), f"{acids}\\ \\mathrm{{HA}},\\quad {20 - acids}\\ \\mathrm{{A^-}}", pos="below", gap=0)
        if k < 2:
            a, b = (x0 + w + 0.3, h / 2), (x0 + w + gap - 0.3, h / 2)
            c.segment(*((b, a) if k == 0 else (a, b)), width=1.1, arrow="->")
    c.view(-0.1, 3 * w + 2 * gap + 0.1, -0.85, h + 0.8)
