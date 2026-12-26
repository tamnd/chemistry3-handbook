"""P6, Chapter 9, fig:lef-check-gap. The account from the heats with an open line for the melting."""

from _p6_09 import FROM_LIGHT, FULL, HEATS, LIGHT, LINES, MANY, arrow, card, page, words
from chb.figlib import figure


@figure("p6-09-check-close-the-gap", size=(FULL, 1.35), kind="drawing",
        alt="A sum in a row: 37.95 for the ice, a question mark for the melting, 6.59 for the water, 147.61 for the steam, minus 28.70 for "
            "the pressure, equals 188.71. Below the question mark: divided from joules a mole by 273.15 kelvin.")
def f(c):
    page(c, FULL, 1.35)
    y = 2.05
    xs = (1.15, 3.35, 5.55, 7.75, 9.95, 12.3)
    names = ("ice", "melting", "water", "steam", "pressing")
    for i, (x, s) in enumerate(zip(xs, names)):
        open_line = i == 1
        card(c, x - 0.85, y - 0.42, x + 0.85, y + 0.42, r"\textbf{?}" if open_line else f"{LINES[i]:.2f}".replace("-", "$-$"),
             color=MANY if open_line else HEATS, k=0.8 if open_line else 0.92, width=1.6 if open_line else 0.8)
        words(c, x, y + 0.85, s, color=MANY if open_line else "ink")
        words(c, x + 1.1, y, "$+$" if i < 4 else "$=$")
    card(c, xs[5] - 0.8, y - 0.42, xs[5] + 0.8, y + 0.42, f"{FROM_LIGHT:.2f}", color=LIGHT)
    words(c, xs[5], y + 0.85, "the spectrum")
    arrow(c, (3.35, 0.85), (3.35, y - 0.5), color=MANY)
    words(c, 3.35, 0.5, "heat of melting, divided by 273.15 K", color=MANY)
