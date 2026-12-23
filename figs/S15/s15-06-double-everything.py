"""S15, Chapter 6, fig:lou-double-everything. The still of the moving figure double-everything: the line of water once, twice, three times."""

from _s15 import MARK, page, table
from _s15_06 import M, eq, group

from chb.figlib import FULL, figure

eq("2 H2 + O2 -> 2 H2O")
MASS = [(2 * k * M["H2"], k * M["O2"], 2 * k * M["H2O"]) for k in (1, 2, 3)]
WORDS = [tuple(f"{v:.1f}" for v in m) for m in MASS]
assert WORDS == [("4.0", "32.0", "36.0"), ("8.1", "64.0", "72.1"), ("12.1", "96.0", "108.1")]


def cell(species, n):
    return lambda c, x, y: group(c, x, y, species, n, 0.17, cols=2 if n > 1 else 1, dx=0.14, dy=0.42)


@figure("s15-06-double-everything", size=(FULL, 2.2), kind="drawing",
        alt="A table with three rows. Once: 2 H2, 1 O2, 2 H2O, and 4.0 g plus 32.0 g is 36.0 g. Twice: 4, 2, 4 molecules, and 8.1 g plus 64.0 g is 72.1 g. Three times: 6, 3, 6 molecules, and 12.1 g plus 96.0 g is 108.1 g.")
def f(c):
    page(c, FULL, 2.2)
    rows = [[name, cell("H2", 2 * k), cell("O2", k), cell("H2O", 2 * k), f"{a} g + {b} g", f"{w} g"]
            for name, k, (a, b, w) in zip(("once", "twice", "three times"), (1, 2, 3), WORDS, strict=True)]
    end = table(c, 0.2, 5.45, (1.9, 2.0, 2.0, 2.0, 3.2, 2.0), rows, heads=("", r"H$_2$", r"O$_2$", r"H$_2$O", "grams before", "grams after"), high=[1.1, 1.3, 1.6], head=0.6)
    c.text((5.1, end - 0.42), "always 2 to 1 to 2", color=MARK)
    c.text((10.7, end - 0.42), "equal, but never 2 to 1 to 2", color=MARK)
