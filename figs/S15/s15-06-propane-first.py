"""S15, Chapter 6, fig:lou-propane-first. Propane balanced in three steps: C, then H, then O."""

from _s15 import MARK, page, table
from _s15_06 import atoms, eq, parse

from chb.figlib import FULL, figure

LINES = (("C", "C3H8 + O2 -> 3 CO2 + H2O"), ("H", "C3H8 + O2 -> 3 CO2 + 4 H2O"), ("O", "C3H8 + 5 O2 -> 3 CO2 + 4 H2O"))
COUNT = [tuple(atoms(s)[a] for s in parse(t)) for a, t in LINES]
assert COUNT == [(3, 3), (8, 8), (10, 10)]


@figure("s15-06-propane-first", size=(FULL, 1.45), kind="drawing",
        alt="Three lines. First C: C3H8 plus O2 to 3 CO2 plus H2O, C is 3 and 3. Then H: C3H8 plus O2 to 3 CO2 plus 4 H2O, H is 8 and 8. O last: C3H8 plus 5 O2 to 3 CO2 plus 4 H2O, O is 10 and 10.")
def f(c):
    page(c, FULL, 1.45)
    rows = [[f"{w} {a}", f"${eq(t, check=a == 'O')}$", f"{a}: {n[0]} and {n[1]}"] for w, (a, t), n in zip(("first", "then", "last"), LINES, COUNT, strict=True)]
    table(c, 0.2, 3.5, (2.4, 7.5, 3.2), rows, heads=("which atom", "the line", "the count"), high=0.9, head=0.6, colours=(None, None, MARK))
