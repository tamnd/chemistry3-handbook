"""S15, Chapter 6, fig:lou-count-table. The atoms on both sides for the three steps of water."""

from _s15 import MARK, page, table
from _s15_06 import atoms, eq, parse

from chb.figlib import FULL, figure

LINES = ("H2 + O2 -> H2O", "H2 + O2 -> 2 H2O", "2 H2 + O2 -> 2 H2O")
FITS = [atoms(parse(t)[0]) == atoms(parse(t)[1]) for t in LINES]
assert FITS == [False, False, True]


def row(text, fits):
    a, b = (atoms(s) for s in parse(text))
    return [f"${eq(text, check=False)}$", *(str(s[x]) for x in "HO" for s in (a, b)), "yes" if fits else "no"]


@figure("s15-06-count-table", size=(FULL, 1.35), kind="drawing",
        alt="A table with a line for each step. H2 plus O2 to H2O: H 2 and 2, O 2 and 1, does not fit. H2 plus O2 to 2 H2O: H 2 and 4, O 2 and 2, does not fit. 2 H2 plus O2 to 2 H2O: H 4 and 4, O 2 and 2, fits.")
def f(c):
    page(c, FULL, 1.35)
    table(c, 0.2, 3.25, (4.6, 1.7, 1.7, 1.7, 1.7, 1.7), [row(t, y) for t, y in zip(LINES, FITS, strict=True)], heads=("line", "H left", "H right", "O left", "O right", "all fit?"),
          high=0.8, head=0.6, colours=(None, None, MARK))
