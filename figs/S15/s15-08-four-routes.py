"""S15, Chapter 8, fig:yld-four-routes. Four reactions and their atom economy."""

from _s15 import STRUT, page, table
from _s15_06 import eq
from _s15_08 import M, MADE

from chb.figlib import FULL, figure, tint

ROWS = (("iron", "Fe2O3 + 3 CO -> 2 Fe + 3 CO2", 2 * M["Fe"], M["Fe2O3"] + 3 * M["CO"]), ("iron", "Fe2O3 + 3 H2 -> 2 Fe + 3 H2O", 2 * M["Fe"], M["Fe2O3"] + 3 * M["H2"]),
        ("ethanol", "C6H12O6 -> 2 C2H5OH + 2 CO2", 2 * M["C2H5OH"], M["C6H12O6"]), ("ethanol", "C2H4 + H2O -> C2H5OH", M["C2H5OH"], M["C2H4"] + M["H2O"]))
AE = [100 * a / b for *_, a, b in ROWS]
assert [f"{v:.1f}" for v in AE] == ["45.8", "67.4", "51.1", "100.0"]


def line(text):
    return lambda c, x, y: c.label((x, y), eq(text), pos="center", box=(5.6, 0.4))


def bar(v):
    """The atom economy as a bar from 0 to 100, with its number."""
    def draw(c, x, y):
        a, w = x - 2.2, 3.0
        c.path([(a, y - 0.17), (a + w * v / 100, y - 0.17), (a + w * v / 100, y + 0.17), (a, y + 0.17)], closed=True, color=None, fill=tint(MADE, 0.5))
        c.path([(a, y - 0.17), (a + w, y - 0.17), (a + w, y + 0.17), (a, y + 0.17)], closed=True, color="muted", width=0.6, dash="dashed")
        c.text((a + w + 0.12, y), STRUT + (rf"{v:.1f} \%" if v < 99.9 else r"100 \%"), pos="right")
    return draw


@figure("s15-08-four-routes", size=(FULL, 1.75), kind="graph",
        alt="A table with a bar for each reaction. Iron with CO: 45.8 percent. Iron with H2: 67.4 percent. Ethanol from sugar, with CO2 as the other product: 51.1 percent. Ethanol from ethene and water: 100 percent.")
def f(c):
    page(c, FULL, 1.75)
    table(c, 0.2, 4.3, (1.9, 6.2, 4.9), [[want, line(t), bar(v)] for (want, t, *_), v in zip(ROWS, AE, strict=True)], heads=("wanted", "reaction", "atom economy"), high=0.82, head=0.65)
