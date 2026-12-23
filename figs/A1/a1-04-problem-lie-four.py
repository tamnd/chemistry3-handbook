"""A1, Chapter 4, the figure of the problem with a false row. The shares of phosphoric acid at five values of the pH, and one row is wrong on purpose."""

from _a1_04 import GREY, PHOS, STRUT, page, shares

from chb.figlib import FULL, figure

PHS = (2, 4, 7, 10, 12)
PHOSPHORIC = (2.15, 7.20, 12.35)                                 # the constants as the problem prints them
ROWS = [[round(100 * a, 1) for a in shares(PHOSPHORIC, p)] for p in PHS]
assert ROWS[2] == [0.0, 61.3, 38.7, 0.0]
ROWS[2] = [0.0, 38.7, 61.3, 0.0]                                 # the lie of the problem
assert all(abs(sum(r) - 100) < 0.01 for r in ROWS)


@figure("a1-04-problem-lie-four", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="A table of the shares of phosphoric acid in percent, for H3PO4, H2PO4 minus, HPO4 two minus and PO4 three minus. "
            + " ".join(f"pH {p}: " + ", ".join(f"{v:.1f}" for v in r) + "." for p, r in zip(PHS, ROWS, strict=True)))
def table(c):
    page(c, FULL, 1.75)
    x = [1.6] + [3.9 + 2.5 * k for k in range(4)]
    for a, words in zip(x, ("pH", *PHOS), strict=True):
        c.text((a, 3.95), STRUT + words, color="mutedtext" if words == "pH" else "ink")
    c.segment((0.7, 3.55), (12.8, 3.55), color=GREY, width=1.0)
    for i, (p, row) in enumerate(zip(PHS, ROWS, strict=True)):
        y = 3.15 - 0.62 * i
        c.text((x[0], y), str(p))
        for a, v in zip(x[1:], row, strict=True):
            c.text((a, y), f"{v:.1f}")
