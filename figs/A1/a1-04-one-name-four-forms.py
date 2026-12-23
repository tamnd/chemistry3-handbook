"""A1, Chapter 4, fig:spc-four-crowds. A hundred molecules of citric acid at four values of the pH, with the bar of their shares."""

from _a1_04 import CIT, CITRIC, STRUT, bar, counts, form, frame, grid_crowd, page

from chb.figlib import FULL, figure

COLOURS = "real"
PH = (2, 4, 5.5, 8)
N = [counts(CITRIC, p) for p in PH]
assert N == [[93, 7, 0, 0], [10, 77, 13, 0], [0, 14, 76, 10], [0, 0, 2, 98]]


@figure("a1-04-one-name-four-forms", size=(FULL, 2.3), aspect="auto", kind="particles",
        alt="Four squares with a hundred dots each. At pH 2 nearly all dots are pale with the digit 0. At pH 4 three quarters carry the digit 1. At pH 5.5 three "
            "quarters carry the digit 2. At pH 8 nearly all are dark with the digit 3. A bar below each square is cut in the same shares.")
def crowds(c):
    page(c, FULL, 2.3)
    for i, (p, n) in enumerate(zip(PH, N, strict=True)):
        x0 = 0.1 + 3.37 * i
        frame(c, x0, 1.95, x0 + 3.13, 5.08, f"pH {p}")
        grid_crowd(c, x0 + 0.215, 2.165, n, cols=10, step=0.3, r=0.143, seed=i + 2)
        bar(c, x0, x0 + 3.13, 1.35, 0.35, [v / 100 for v in n])
    for k, name in enumerate(CIT):
        x = 1.0 + 3.15 * k
        form(c, x, 0.5, k, 0.2)
        c.text((x + 0.35, 0.5), STRUT + name, pos="right")

