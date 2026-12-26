"""B3, Chapter 2, fig:dhm-weak-and-strong. The mean worth of the steps in a window of 25 letters along the gene of insulin, from the ten steps of _b3_numbers."""

from _b3 import DNA, WRONG, note, page
from _b3_01 import plot, words
from _b3_numbers import gene, step
from _b3_strand import gene_line
from chb.figlib import FULL, figure

WINDOW = 25


def means(letters):
    """(middle letter counted from 1, mean of the steps in the window)."""
    worth = [step(letters[i:i + 2]) for i in range(len(letters) - 1)]
    return [(i + 1 + WINDOW // 2, sum(worth[i:i + WINDOW - 1]) / (WINDOW - 1)) for i in range(len(letters) - WINDOW + 1)], sum(worth) / len(worth)


@figure("b3-02-weak-and-strong", size=(FULL, 3.2), aspect="auto", kind="graph",
        alt="A ragged line along the 1431 letters of the gene. It moves about the mean of minus 6.5 kilojoules per mole. Its lowest place, minus 4.8, is near letter 556 in the second intron, and its highest, minus 7.6, near letter 1378 in the last exon.")
def weak_and_strong(c):
    page(c, FULL, 3.2)
    points, mean = means(gene())
    weak, strong = max(points, key=lambda p: p[1]), min(points, key=lambda p: p[1])
    if abs(weak[0] - 556) > 1 or strong[0] != 1378 or [round(v, 1) for v in (mean, weak[1], strong[1])] != [-6.5, -4.8, -7.6]:
        raise ValueError(f"{weak} {strong} {mean} are not the numbers of the text")
    at = plot(c, 1.3, 2.5, 11.8, 4.7, (1, 1431), (-4, -8), [], [-4, -5, -6, -7, -8], "", "mean worth of a step, kJ/mol", ywords=[f"$-{k}$" for k in (4, 5, 6, 7, 8)])
    c.segment(at(1, mean), at(1431, mean), color=WRONG, width=1.1, dash="dashed")
    c.path([at(*p) for p in points], color=DNA, width=1.4)
    for (n, v), text, pos, dx, dy in ((weak, "near letter 556", "right", 0.2, -0.1), (strong, "near letter 1378", "left", -0.2, 0.15)):
        p = at(n, v)
        c.circle(p, 0.11, fill="white", color=WRONG, width=1.6)
        words(c, p[0] + dx, p[1] + dy, text, pos, WRONG)
    p = at(1050, -4.32)
    words(c, *p, "dashed: the mean of all steps", colour=WRONG)
    gene_line(c, 1.3, 1.45, 11.8, 0.4, marks=False)
    note(c, 13.1, 0.35, "computed from the ten steps")
