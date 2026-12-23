"""S15, Chapter 4, fig:kar-litres-of-gay-lussac. The litres of hydrogen chloride and the litres of steam, as cubes."""

from _s15 import STRUT, WATER, page
from _s15_04 import CHLORINE, HYDROGEN, OXYGEN, cube

from chb.figlib import FULL, figure

A = 1.25


def row(c, y, first, second, last):
    x = 1.5
    for k, (n, colour, name) in enumerate((first, second, last)):
        for i in range(n):
            cube(c, x + 1.8 * i, y, A, colour)
        c.text((x + (1.8 * (n - 1) + A) / 2, y - 0.4), STRUT + f"{n} L of {name}")
        x += 1.8 * (n - 1) + 1.65
        if k == 0:
            c.text((x + 0.55, y + 0.75), "+", size="Large")
            x += 1.2
        elif k == 1:
            c.arrow((x + 0.3, y + 0.75), (x + 1.5, y + 0.75), width=1.3)
            x += 1.95


@figure("s15-04-litres-of-gay-lussac", size=(FULL, 2.3), kind="drawing",
        alt="Two rows of cubes of one size, each cube one litre. Upper row: 1 L of hydrogen plus 1 L of chlorine give 2 L of hydrogen chloride. Lower row: 2 L of hydrogen plus 1 L of oxygen give 2 L of steam.")
def litres(c):
    page(c, FULL, 2.3)
    row(c, 3.7, (1, HYDROGEN, "hydrogen"), (1, CHLORINE, "chlorine"), (2, "#B45309", "hydrogen chloride"))
    row(c, 0.7, (2, HYDROGEN, "hydrogen"), (1, OXYGEN, "oxygen"), (2, WATER, "steam"))
