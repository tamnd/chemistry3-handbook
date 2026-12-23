"""A1, Chapter 4, fig:spc-weak-is-not-whole. A hundred molecules of ethanoic acid in water, in a buffer and in blood."""

from _a1_04 import STRUT, W, counts, grid_crowd, page, solve

from chb.figlib import FULL, figure

ETH = (4.757,)
OWN = solve([(ETH, 0.1, 0)])
ROWS = [("in water, nothing else", f"0.1 mol/L makes pH {OWN:.2f}", counts(ETH, OWN)), ("in a buffer", "others hold pH 5", counts(ETH, 5)), ("in blood", "others hold pH 7.4", counts(ETH, 7.4))]
assert [n[1] for _, _, n in ROWS] == [1, 64, 100]


@figure("a1-04-error-acid-is-one-thing", size=(FULL, 2.35), aspect="auto", kind="particles",
        alt="Three squares with 100 dots each. In water with nothing else, at pH 2.88, one dot is dark: it has lost its proton. In a buffer of pH 5 there are 64 dark dots. In blood, at "
            "pH 7.4, all are dark.")
def three(c):
    page(c, FULL, 2.35)
    for i, (head, foot, numbers) in enumerate(ROWS):
        x = W * (i + 0.5) / 3
        grid_crowd(c, x - 1.62, 1.35, numbers, 10, 0.36, 0.15, seed=5 + i)
        c.text((x, 5.35), STRUT + head)
        c.text((x, 0.8), STRUT + foot, color="mutedtext", size="small")
        c.text((x, 0.3), STRUT + f"{numbers[1]} of 100 split", size="small")
