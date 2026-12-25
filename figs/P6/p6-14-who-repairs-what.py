"""P6, Chapter 14, fig:top-who-repairs. Four faults of the count, their directions and the volumes that repair them."""

from _p6_14 import ENERGY, FULL, GREY, page, SMALL, table, WAY, words

from chb.figlib import figure


@figure("p6-14-who-repairs-what", size=(FULL, 3.0), kind="drawing",
        alt="A table with four rows. Ways that return: too large, in liquids and when the line stands badly, P14. The tunnel: too "
        "small, for light atoms in the cold, Q16. Nobody refills the top: too large, in a thin gas, P4. The map is not exact: "
        "both directions, always, Q12.")
def f(c):
    page(c, FULL, 3.0)
    heads = ("fault", "the count is", "when it is large", "repaired in")
    body = (("ways that return", "too large", "in liquids; a line in a bad place", "P14"),
            ("the tunnel", "too small", "light atoms, in the cold", "Q16"),
            ("nobody refills the top", "too large", "thin gas, small molecules", "P4, Ch. 9"),
            ("the map is not exact", "one or the other", "always a little", "Q12"))
    table(c, 0.3, 13.1, (6.9, 5.7, 4.3, 2.9, 1.5), (0.9, 4.6, 7.4, 11.5), heads, body, size=SMALL)
    for y, way in ((5.7, 1), (4.3, -1), (2.9, 1), (1.5, 0)):
        for s in ((1, -1) if not way else (way,)):
            c.arrow((0.5, y - 0.35 * s if way else y), (0.5, y + 0.35 * s), color=ENERGY if s > 0 else WAY, width=1.8)
    words(c, 0.3, 0.4, "arrow up: the count is too large. Arrow down: too small.", pos="right", size=SMALL, color=GREY)
