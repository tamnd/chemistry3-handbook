"""S15, Chapter 10, fig:lit-check-volume. A table with gaps."""

from _s15 import page, table
from _s15_10 import F, MASS, VM

from chb.figlib import FULL, figure

assert f"{2 / MASS['He'] * VM:.3g}" == "12.4" and f"{6.2 / VM * 32:.3g}" == "8" and f"{2.48 / VM * MASS['CH4']:.3g}" == "1.6"


@figure("s15-10-check-volume", size=(0.95 * FULL, 1.75), kind="drawing",
        alt="A table with four columns: gas, grams, moles, litres. Helium: 2.00 g, moles empty, litres empty. Oxygen: grams empty, moles empty, 6.20 L. Methane: grams empty, moles empty, 2.48 L.")
def draw(c):
    page(c, 0.95 * FULL, 1.75)
    E = lambda c, x, y: c.rounded_rect(x - 1.0, y - 0.28, x + 1.0, y + 0.28, 0.05, color="muted", width=0.8, dash="dashed", fill="white")
    table(c, 0.4, 4.1, [3.4, 2.8, 2.8, 2.8], [["helium, He", "2.00 g", E, E], ["oxygen, " + F["O2"], E, E, "6.20 L"], ["methane, " + F["CH4"], E, E, "2.48 L"]],
          heads=["gas", "grams", "moles", "litres"], high=0.95)
