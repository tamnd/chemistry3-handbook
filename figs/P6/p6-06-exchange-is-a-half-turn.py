"""P6, Chapter 6, fig:oph-exchange. Half a turn exchanges the places, and a second step exchanges the spins."""

from _p6_06 import EVEN, FULL, GREY, MANY, MARK, ODD, SMALL, STORE, arrow, page, spin_arrow, tint, words

from chb.figlib import figure


def proton(c, x, y, name, up, color, light):
    c.circle((x, y), 0.62, color=color, width=1.2, fill=tint(color, 0.9 if light else 0.62), layer=MARK)
    k = 0.42 if up else -0.42
    c.segment((x, y - k), (x, y + k), width=1.8, arrow="->", layer=MARK)
    words(c, x, y - 1.0, name, color=color)


@figure("p6-06-exchange-is-a-half-turn", size=(FULL, 2.4), kind="drawing",
        alt="Three pictures of a molecule with the protons 1 and 2. Start: 1 on the left with the spin up, 2 on the right with the spin "
            "down. After half a turn: 2 on the left with the spin down, 1 on the right with the spin up. After the exchange of the "
            "spins: 2 on the left with the spin up, 1 on the right with the spin down.")
def f(c):
    page(c, FULL, 2.4)
    y = 3.1
    one, two = ("1", ODD, False), ("2", EVEN, True)
    for x, left, right, a, b in ((1.95, one, two, True, False), (6.75, two, one, False, True), (11.55, two, one, True, False)):
        for k, (name, color, light), up in ((-1, left, a), (1, right, b)):
            proton(c, x + 0.6 * k, y, name, up, color, light)
    for x, s in ((1.95, "the start"), (6.75, "the places are exchanged"), (11.55, "and the spins, too")):
        words(c, x, 5.35, s, color=STORE)
    for x, s, t in ((4.35, "half a turn", "of the molecule"), (9.15, "exchange", "the spins")):
        arrow(c, (x - 0.65, y), (x + 0.65, y), color=MANY, width=1.8)
        words(c, x, y + 0.55, s, size=SMALL, color=MANY)
        words(c, x, y - 0.5, t, size=SMALL, color=MANY)
    for a in (55, 235):
        spin_arrow(c, 1.95, y, 1.5, a, a + 70, color=MANY, width=1.2)
    words(c, 6.75, 0.5, "The spins ride on their protons. Only both steps together exchange the two protons.", size=SMALL, color=GREY)
