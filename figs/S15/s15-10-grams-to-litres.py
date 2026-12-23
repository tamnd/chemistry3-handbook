"""S15, Chapter 10, fig:lit-grams-to-litres. Three masses of carbon dioxide as cubes. The still picture of interactive/grams-to-litres."""

from _s15 import page
from _s15_10 import MASS, VM, cube, words

from chb.figlib import FULL, figure

ROWS = ((1, "0.0227", 0.563), (5, "0.114", 2.82), (44, "1.00", 24.8))
for _g, _n, _v in ROWS:
    assert f"{_g / MASS['CO2']:#.3g}" == _n and f"{_g / MASS['CO2'] * VM:.3g}" == f"{_v:g}"


@figure("s15-10-grams-to-litres", size=(FULL, 2.3), kind="drawing",
        alt="Three cubes of carbon dioxide at 25 degrees and 1 bar, drawn to one scale. 1 g is 0.0227 mol and 0.563 L. 5 g are 0.114 mol and 2.82 L. 44 g are 1.00 mol and 24.8 L.")
def draw(c):
    page(c, FULL, 2.3)
    for x, (g, n, v) in zip((2.0, 5.9, 10.6), ROWS, strict=True):
        a = 0.097 * (v * 1000) ** (1 / 3)
        cube(c, x - 0.65 * a, 2.0, a)
        words(c, x, 1.5, [f"{g} g", f"{n} mol", f"{v} L"])
