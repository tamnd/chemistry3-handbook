"""P6, Chapter 7, fig:keq-two-roads. Two roads to one constant."""

from _p6_07 import ENERGY, FACTOR, FULL, GREY, MANY, SMALL, STORE, WAY, arrow, card, page, words

from chb.figlib import figure


@figure("p6-07-error-k-needs-a-calorimeter", size=(FULL, 2.3), kind="drawing",
        alt="Upper road: calorimeter, then heats and entropies, then the Gibbs energy of the reaction, then K. Lower road: spectrum, then the "
            "levels, then sums and floor, then the same K.")
def f(c):
    page(c, FULL, 2.3)
    rows = ((4.4, STORE, "calorimeter", ("heats and", "entropies"), r"$\Delta G^\circ$", "$-RT \\ln K$"),
            (1.45, WAY, "spectrum", ("the levels", "of each molecule"), None, None))
    for y, color, a, b, d, _ in rows:
        card(c, 0.3, y - 0.55, 2.7, y + 0.55, a, color=color)
        arrow(c, (2.8, y), (3.6, y))
        card(c, 3.7, y - 0.55, 6.6, y + 0.55, list(b), color=MANY, size=SMALL)
        arrow(c, (6.7, y), (7.5, y))
        if d:
            card(c, 7.6, y - 0.55, 10.0, y + 0.55, d, color=ENERGY)
        else:
            card(c, 7.6, y - 0.55, 10.0, y + 0.55, ["sums and", "the floor"], color=FACTOR, size=SMALL)
    arrow(c, (10.1, 4.3), (11.3, 3.45))
    arrow(c, (10.1, 1.55), (11.3, 2.4))
    card(c, 11.4, 2.3, 13.2, 3.55, "$K$", color="ink")
    words(c, 5.15, 5.35, "you weigh and warm the gas", size=SMALL, color=GREY)
    words(c, 5.15, 0.45, "you send light through it and count", size=SMALL, color=GREY)
