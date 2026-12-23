"""Q1, Chapter 7, fig:gue-next-levels. All energies of the matrix for the box with the step, for 1, 2, 3, 4 and 6 blocks."""

from _q1_07 import BELLS, FULL, INK, PLUS, TOTAL, TRUE, frame, page, solve, step_matrix, text

from chb.figlib import figure

H = 3.2
SIZES = (1, 2, 3, 4, 6)
LEVELS = {n: solve(step_matrix(n))[0] for n in SIZES}
SHOWN = [e for e in TRUE if e < 20]
assert len(SHOWN) == 4 and all(LEVELS[n][k] >= TRUE[k] - 1e-9 for n in SIZES for k in range(n)) and round(LEVELS[6][1], 4) == 5.1703


@figure("q1-07-next-levels", size=(FULL, H), kind="graph",
        alt="Five columns of short lines for matrices with 1, 2, 3, 4 and 6 blocks. Four dashed lines cross them at the true levels 1.77, 5.17, 9.97 and 17.05. Each short line stands on a dashed line or a little over it. The "
            "first column has one level at 2, the second has two.")
def levels(c):
    page(c, FULL, H)
    f = frame(c, (0.4, 5.6), (0, 20), (1.2, 1.1, 10.4, 7.0))
    f.axes("", "E/E_1", xticks=[], yticks=[0, 5, 10, 15, 20], over=0.2)
    for k, e in enumerate(SHOWN):
        c.segment(f(0.4, e), f(5.6, e), color=TOTAL, width=0.9, dash="dashed")
        text(c, *f(5.6, e), f"level {k + 1}: {e:.2f}", INK, "right", gap=4)
    for i, n in enumerate(SIZES, 1):
        for e in LEVELS[n]:
            if e < 20:
                c.segment(f(i - 0.3, e), f(i + 0.3, e), color=PLUS, width=2.4)
        text(c, f(i, 0)[0], 0.78, f"{n}", INK)
    text(c, 5.8, 0.25, "number of blocks", INK)
