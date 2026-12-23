"""S15, Chapter 3, fig:tbl-pick-a-gram. The still of the moving figure pick-a-gram: 10 g each of water, salt and sugar, and their moles as bars."""

from _s15 import MARK, page
from _s15_03 import TEN, weigh

from chb.figlib import FULL, figure, tint

GRAMS = 10
PILES = {name: float(f"{TEN[name][0]:.3g}") for name in ("water", "salt", "sugar")}      # three digits in a sum: 18.0, 58.4, 342
assert [f"{GRAMS / m:.2g}" for m in PILES.values()] == ["0.56", "0.17", "0.029"]


@figure("s15-03-pick-a-gram", size=(FULL, 2.45), kind="drawing",
        alt="Three pocket scales with 10 g each of water, salt and sugar. Over each one stands a bar for the moles: 0.56 mol for water, 0.17 mol for salt, 0.029 mol for sugar.")
def f(c):
    page(c, FULL, 2.45)
    base = 2.1
    c.segment((0.6, base), (12.9, base), width=0.9)
    for x, (name, mass) in zip((2.3, 6.73, 11.16), PILES.items(), strict=True):
        n = GRAMS / mass
        h = 5.2 * n
        c.path([(x - 0.6, base), (x + 0.6, base), (x + 0.6, base + h), (x - 0.6, base + h)], closed=True, width=0.8, fill=tint(MARK, 0.5))
        c.label((x, base + h + 0.05), rf"{n:.2f}\ \mathrm{{mol}}" if n > 0.1 else rf"{n:.3f}\ \mathrm{{mol}}", pos="above", color=MARK)
        weigh(c, x, 0.9, "10 g", name, w=2.4)
    c.text((4.6, 4.6), "bars: moles", pos="right", color=MARK)
    c.text((4.6, 4.15), "scales: grams, three times the same", pos="right")
