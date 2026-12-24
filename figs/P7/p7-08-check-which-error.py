"""P7, Chapter 8, fig:wal-check-which-error. Four measurements, for question 1. The readings are not shown."""

import math

from _p7 import page
from _p7_08 import NA, grid

from chb.figlib import FULL, figure

K_GLASS = 1e-12


def shown(true, sodium, celsius=25, bulb=0.0, inner=1.0):
    """The reading of a meter that is set for 25 degrees Celsius and shows 7 for the voltage zero."""
    felt = -math.log10(10**-true + K_GLASS * sodium)
    return 7 + (felt - 7) * (celsius + 273.15) / 298.15 * inner / (bulb + inner)


assert [round(v, 2) for v in (shown(13, 1), shown(3, 0.1), shown(4, 0.1, 5), shown(4, 0.1, bulb=100, inner=10))] == [11.96, 3.0, 4.2, 6.73]


@figure("p7-08-check-which-error", size=(FULL, 2.4), kind="drawing",
        alt="A table with four rows. A: true pH 13, 1 mole per litre of sodium, 25 degrees, a good meter. B: pH 3, 0.1 of sodium, 25 degrees, a good meter. C: pH 4, "
            "0.1, 5 degrees, a good meter that is set for 25 degrees. D: pH 4, 0.1, 25 degrees, a simple meter with a resistance of 10 megohms.")
def which(c):
    page(c, FULL, 2.4)
    grid(c, 0.3, 5.75, (0.9, 1.9, 2.4, 2.4, 5.3), [
        ["", "true pH", NA + ", mol/L", "sample", "meter"],
        ["A", "13", "1", "25 °C", "good, set for 25 °C"],
        ["B", "3", "0.1", "25 °C", "good, set for 25 °C"],
        ["C", "4", "0.1", "5 °C", "good, set for 25 °C"],
        ["D", "4", "0.1", "25 °C", "simple, only 10 megohm"],
    ], h=0.85)
    c.text((0.42, 0.85), r"\strut The bulb itself has 100 megohm. A good meter has far more.", pos="right", gap=0, color="mutedtext")
