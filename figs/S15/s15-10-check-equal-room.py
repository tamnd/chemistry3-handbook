"""S15, Chapter 10, fig:lit-check-equal-room. Three cubes for a question."""

from _s15 import page
from _s15_10 import F, VM, cube, words

from chb.figlib import FULL, figure

assert f"{2 * VM:.3g}" == "49.6"


@figure("s15-10-check-equal-room", size=(0.9 * FULL, 2.0), kind="drawing",
        alt="Three cubes at the same temperature and pressure. Cube A, the largest: hydrogen, 49.6 L. Cube B: carbon dioxide, 1 mol. Cube C: helium, 24.8 L.")
def draw(c):
    page(c, 0.9 * FULL, 2.0)
    for x, a, name, t in ((0.5, 2.8 * 2 ** (1 / 3) * 0.82, "A", (F["H2"], "49.6 L")), (5.0, 2.3, "B", (F["CO2"], "1 mol")), (9.0, 2.3, "C", (F["He"], "24.8 L"))):
        cube(c, x, 0.75, a)
        words(c, x + a / 2, 0.75 + a / 2 + 0.21, t)
        words(c, x + a / 2, 0.38, name)
