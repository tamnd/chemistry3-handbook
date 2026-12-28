"""B3, Chapter 3, fig:pkg-price. The energy to bend 146 pairs to a circle against its radius, E = RT P L / (2 r^2) (eq:pkg-bend)."""

from _b3 import DNA, WRONG, cross, page
from _b3_01 import plot, words
from chb.figlib import FULL, figure

RT, P, L = 8.314462618 * 298.15 / 1000, 50.0, 146 * 0.332


def price(r):
    return RT * P * L / (2 * r * r)


@figure("b3-03-price-of-a-bend", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="A curve that falls steeply: at a radius of 3 nanometres the bend costs 334 kilojoules per mole, at 10 nanometres 30, and at 20 nanometres almost nothing. Two crosses mark the bead: 4.2 nanometres with 170 and 4.6 nanometres with 142 kilojoules per mole.")
def bend(c):
    page(c, FULL, 2.75)
    if [round(price(r)) for r in (4.2, 4.6)] != [170, 142]:
        raise ValueError((price(4.2), price(4.6)))
    at = plot(c, 1.5, 1.05, 11.4, 5.0, (0, 20), (0, 350), [0, 5, 10, 15, 20], [0, 100, 200, 300], "radius of the circle, nm", "price of the bend, kJ/mol")
    c.path([at(r / 20, price(r / 20)) for r in range(59, 401)], color=DNA, width=2.0)
    for r, text in ((4.2, "4.2 nm: 170 kJ/mol"), (4.6, "4.6 nm: 142 kJ/mol")):
        x, y = at(r, price(r))
        cross(c, x, y, 0.13, WRONG, 1.8)
        words(c, x + 0.35, y + 0.08, text, "right", WRONG)
    for r in (10, 20):
        x, y = at(r, price(r))
        words(c, x, y + 0.35, f"{price(r):.2g}", colour="mutedtext")
