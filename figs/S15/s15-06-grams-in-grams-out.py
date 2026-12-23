"""S15, Chapter 6, fig:lou-grams-in-grams-out. The still of the moving figure grams-in-grams-out, for 1.0, 5.0 and 8.4 g of baking soda."""

from _s15 import COUNTS, STRUT, page, table
from _s15_06 import M

from chb.figlib import FULL, figure, tint

IN = (1.0, 5.0, 8.4)
N = [m / M["NaHCO3"] for m in IN]
OUT = [n * M["CO2"] for n in N]
MOL, GAS = ("0.0119", "0.0595", "0.100"), ("0.52", "2.6", "4.4")
assert [f"{n:.3g}" for n in N[:2]] == list(MOL[:2]) and f"{N[2]:.3f}" == MOL[2] and [f"{g:.2g}" for g in OUT] == list(GAS)


def bar(value, words, colour):
    """A lying bar, 0.33 cm for each gram, with its number behind it."""
    def draw(c, x, y):
        x0 = x - 1.95
        c.path([(x0, y - 0.18), (x0 + 0.33 * value, y - 0.18), (x0 + 0.33 * value, y + 0.18), (x0, y + 0.18)], closed=True, width=0.7, fill=tint(colour, 0.6))
        c.text((x0 + 0.33 * value + 0.05, y), STRUT + words, pos="right")
    return draw


@figure("s15-06-grams-in-grams-out", size=(FULL, 1.6), kind="graph",
        alt="A table with three rows. 1.0 g of soda is 0.0119 mol, gives 0.0119 mol of CO2, and this is 0.52 g. 5.0 g is 0.0595 mol and gives 2.6 g. 8.4 g is 0.100 mol and gives 4.4 g. Bars show the grams.")
def f(c):
    page(c, FULL, 1.6)
    rows = [[bar(m, f"{m:.1f} g", "#6B7280"), f"{n} mol", f"{n} mol", bar(g, f"{w} g", COUNTS)] for m, n, g, w in zip(IN, MOL, OUT, GAS, strict=True)]
    table(c, 0.2, 3.85, (4.2, 2.45, 2.45, 4.0), rows, heads=("baking soda, grams", "moles of soda", r"moles of CO$_2$", r"CO$_2$, grams"), high=1.0, head=0.65)
