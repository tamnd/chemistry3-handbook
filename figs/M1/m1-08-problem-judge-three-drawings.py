"""M1, Chapter 8, fig:cei-problem-judge. Forty units after a while above the ceiling, in three drawings."""

from _m1_08 import FULL, W, figure, free, page, panel, spots, strand, words

SETS = (("(a)", (8, 8), 24), ("(b)", (4, 5, 3, 6, 4), 18), ("(c)", (5, 3, 2, 4, 2, 6, 2, 3, 5, 4, 4), 0))
assert all(sum(chains) + n == 40 for _, chains, n in SETS)


@figure("m1-08-problem-judge-three-drawings", size=(FULL, 2.25), kind="particles",
        alt="Three drawings with 40 units each. a: two chains of 8 units and 24 free monomers. b: five chains with 4, 5, 3, 6 and 4 units and 18 free monomers. c: eleven pieces with 5, 3, 2, 4, 2, 6, 2, 3, 5, 4 and 4 units and no free monomer.")
def f(c):
    page(c, FULL, 2.25)
    wide = (W - 0.2) / 3
    for k, (name, chains, n) in enumerate(SETS):
        x0 = 0.1 + k * wide
        panel(c, x0 + 0.05, 0.75, x0 + wide - 0.05, 5.6)
        words(c, x0 + wide / 2, 0.35, name)
        busy, x, y = [], x0 + 0.4, 5.2
        step = 1.1 if k == 2 else 0.85 if k == 1 else 2.0
        for m in chains:
            if k < 2 or x + 0.27 * (m - 1) > x0 + wide - 0.3:
                x, y = x0 + (0.4 if k == 2 else 0.4 + 0.45 * (len(busy) % 3)), y - step
            places = [(x + 0.27 * j, y + (0.13 if j % 2 else 0)) for j in range(m)]
            strand(c, places, "--", 0.1)
            busy += places
            x += 0.27 * (m - 1) + 0.55
        for p in spots(n, (x0 + 0.3, 1.0, x0 + wide - 0.3, 5.35), 3 + k, 0.33, busy):
            free(c, p)
