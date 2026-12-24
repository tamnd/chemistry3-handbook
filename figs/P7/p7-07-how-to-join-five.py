"""P7, Chapter 7, fig:btv-how-to-join-five. Seven resistances from five resistors of 1000 ohm."""

from _p7 import STRUT, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

ROWS = ((5, 5000), (3, 3000), (2, 2000), (1, 1000))
SIDES = ((2, 500), (3, 333), (5, 200))
assert all(1000 * n == ohm for n, ohm in ROWS) and all(round(1000 / n) == ohm for n, ohm in SIDES)


@figure("p7-07-how-to-join-five", size=(FULL, 3.0), kind="drawing",
        alt="Seven groups of equal resistors of 1000 ohm. In a row: five give 5000 ohm, three give 3000, two give 2000, one gives 1000. Side by side: two give "
            "500 ohm, three give 333, five give 200.")
def join(c):
    page(c, FULL, 3.0)
    c.text((0.2, 7.2), STRUT + r"\textbf{in a row}", pos="right", gap=0)
    c.text((8.4, 7.2), STRUT + r"\textbf{side by side}", pos="right", gap=0)
    for k, (n, ohm) in enumerate(ROWS):
        y = 6.1 - 1.6 * k
        for m in range(n):
            ph.resistor(c, (0.2 + 1.15 * m, y), (1.35 + 1.15 * m, y), iec=True, size=0.7)
        c.text((0.3 + 1.15 * n, y), STRUT + f"{ohm} ohm", pos="right", gap=2)
    y = 6.1
    for n, ohm in SIDES:
        a, b = 8.7, 10.7
        low = y - 0.42 * (n - 1)
        for m in range(n):
            ph.resistor(c, (a, y - 0.42 * m), (b, y - 0.42 * m), iec=True, size=0.7)
        ph.wire(c, [(a, y), (a, low)])
        ph.wire(c, [(b, y), (b, low)])
        middle = (y + low) / 2
        ph.wire(c, [(a - 0.35, middle), (a, middle)])
        ph.wire(c, [(b, middle), (b + 0.35, middle)])
        c.text((b + 0.4, middle), STRUT + f"{ohm} ohm", pos="right", gap=2)
        y = low - 1.0
