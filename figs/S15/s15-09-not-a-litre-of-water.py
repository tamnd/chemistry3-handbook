"""S15, Chapter 9, fig:mlr-not-a-litre-of-water. One mole of sugar on a litre of water, and one mole filled up to a litre."""

from _s15 import MARK, page
from _s15_09 import SUGAR, rows_of, tank_dots, words

from chb.figlib import FULL, figure

LINES = [(float(r["sugar_percent"]), float(r["density_g_ml"])) for r in rows_of("F2/sugar-densities/extract/densities.csv")]


def density(p):
    """Grams in 1 mL of sugar water with p percent of sugar, on a straight line between two lines of the table."""
    return next(a + (b - a) * (p - u) / (v - u) for (u, a), (v, b) in zip(LINES, LINES[1:], strict=False) if u <= p <= v)


WHOLE = SUGAR + 1000 * density(0)
VOLUME = WHOLE / density(100 * SUGAR / WHOLE) / 1000
assert f"{VOLUME:.2f}" == "1.21"
assert f"{1 / VOLUME:.2f}" == "0.83"


@figure("s15-09-not-a-litre-of-water", size=(FULL, 2.75), kind="drawing",
        alt="Two jugs with a line at one litre, and one mole of sugar in each. Left, one litre of water was poured in: the liquid stands over the line, at 1.21 L, and it has 0.83 mol/L. "
            "Right, it was filled up to the line: 1.00 L and 1.00 mol/L.")
def f(c):
    page(c, FULL, 2.75)
    k, y = 3.3, 1.45
    for x, v, name, seed in ((3.5, VOLUME, "first 1 L of water, then the sugar", 4), (9.85, 1.0, "first the sugar, then up to the line", 6)):
        tank_dots(c, x, y, 3.1, 4.6, k * v, 20, seed)
        c.segment((x - 1.75, y + k), (x + 1.75, y + k), color=MARK, width=1.1, dash="dashed")
        words(c, x + 1.85, y + k, "1 L", pos="right", gap=0, color=MARK)
        words(c, x, 6.5, name)
        words(c, x, 0.95, [f"1.00 mol in {v:.2f} L", f"{1 / v:.2f} mol/L"])
