"""Q1, Chapter 12, fig:huc-number-your-atoms. Four settings of interactive/number-your-atoms."""

from _q1_12 import FULL, TMM, alpha, chain, levels, lines, matrix, num, numbers, np, page, ring, solve, sticks, table

from chb.figlib import figure

CASES = (
    ("chain", chain(4), [(-0.95, -0.28), (-0.32, 0.28), (0.32, -0.28), (0.95, 0.28)], (1.618, 0.618, -0.618, -1.618)),
    ("branch", TMM, [(0, 0), (0, 0.72), (-0.72, -0.42), (0.72, -0.42)], (1.732, 0, 0, -1.732)),
    ("square", ring(4), [(-0.4, 0.4), (0.4, 0.4), (0.4, -0.4), (-0.4, -0.4)], (2, 0, 0, -2)),
    ("three and a tail", ring(3) + [(0, 3)], [(0.0, 0.0), (-0.8, 0.45), (-0.8, -0.45), (0.9, 0)], (2.170, 0.311, -1, -1.481)),
)


@figure("q1-12-number-your-atoms", size=(FULL, 3.55), kind="drawing",
        alt="Four molecules with four numbered atoms, side by side: a chain, a branch, a square and a ring of three with a tail. Under each is its table of zeros and "
            "ones and under the table its levels with four electrons. The numbers x are 1.618, 0.618 and their negatives; 1.732, twice 0 and minus 1.732; 2, twice 0 "
            "and minus 2; 2.170, 0.311, minus 1 and minus 1.481.")
def four(c):
    page(c, FULL, 3.55)
    for k, (name, bonds, xy, xs) in enumerate(CASES):
        x0 = 1.95 + 3.2 * k
        x, _ = solve(4, bonds)
        assert np.allclose(x, xs, atol=0.0006), (name, x)
        lines(c, x0, 8.65, name)
        p = [(x0 + a, 7.4 + b) for a, b in xy]
        sticks(c, p, bonds, width=1.5)
        numbers(c, p)
        table(c, x0 - 0.88, 5.85, matrix(4, bonds), cell=0.44)
        levels(c, x0 - 0.1, 1.95, 0.72, x, 4, w=0.52, gap=0.12, h=0.36, names=lambda v: num(v))
    alpha(c, 0.75, 13.2, 1.95)
