"""S15, Chapter 5, fig:pct-ratio-finder. The four steps for rust, line by line, with times 1 and times 2. The still twin of
interactive/ratio-finder."""

from _s15 import COUNTS, MARK, page, table
from _s15_05 import WALL, ball

from chb.figlib import FULL, figure

FE, O = 69.9 / WALL["Fe"], 30.1 / WALL["O"]
assert (f"{FE:.3f}", f"{O:.3f}", f"{O / FE:.2f}", f"{2 * O / FE:.2f}") == ("1.252", "1.881", "1.50", "3.01")


def head(symbol):
    return lambda c, x, y: ball(c, x, y, symbol, r=0.27)


@figure("s15-05-ratio-finder", size=(FULL, 2.0), kind="drawing",
        alt="A table for rust with columns for Fe and O. The slip: 69.9 and 30.1 percent. Moles in 100 g: 1.252 and 1.881. Divided by the smallest: 1.00 and 1.50. Times 1: 1.00 and 1.50, a half is left. "
            "Times 2: 2.00 and 3.01, both whole, Fe2O3.")
def f(c):
    page(c, FULL, 2.0)
    rows = [("the slip", r"69.9\,\%", r"30.1\,\%", ""), ("moles in 100 g", f"{FE:.3f}", f"{O:.3f}", ""), ("divide by the smallest", "1.00", f"{O / FE:.2f}", ""),
            ("times 1", "1.00", f"{O / FE:.2f}", "a half is left"), ("times 2", "2.00", f"{2 * O / FE:.2f}", r"$\text{both whole: }\mathrm{Fe_2O_3}$")]
    table(c, 0.2, 4.95, (4.2, 2.5, 2.5, 3.7), rows, heads=("rust", head("Fe"), head("O"), ""), high=0.78, head=0.8, colours=[None, None, None, COUNTS, MARK])
