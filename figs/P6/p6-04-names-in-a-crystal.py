"""P6, Chapter 4, fig:mon-crystal. An exchange in a crystal is a new way, an exchange in a gas is not."""

from _p6_04 import ENERGY, FULL, GREY, SMALL, WAY, arrow, named, page, rect, disc, words

from chb.figlib import figure

ENERGIES = ((0, 1, 0), (2, 0, 1), (0, 0, 3))


@figure("p6-04-names-in-a-crystal", size=(FULL, 3.0), kind="drawing",
        alt="Left, a crystal of nine atoms in rows 1 to 3 and places a to c, each with its number of packets of energy. "
            "Under it the same crystal after the atoms at a2 and c3 have exchanged their 2 and 3 packets: it is another "
            "way. Right, a gas with four atoms on some of its many states, before and after an exchange of two atoms: "
            "the pictures are the same, one way.")
def f(c):
    page(c, FULL, 3.0)
    words(c, 3.3, 7.25, "a crystal: each place is an address")
    words(c, 10.1, 7.25, "a gas: no addresses")
    for part, y in enumerate((4.35, 0.75)):
        rows = [list(r) for r in ENERGIES]
        if part:
            rows[1][0], rows[2][2] = rows[2][2], rows[1][0]
        for i in range(3):
            words(c, 1.5, y + 1.7 - 0.8 * i, str(i + 1), size=SMALL, color=GREY)
            words(c, 2.3 + 0.95 * i, y + 2.3, "abc"[i], size=SMALL, color=GREY)
            for j in range(3):
                here = (i, j) in ((1, 0), (2, 2))
                named(c, 2.3 + 0.95 * j, y + 1.7 - 0.8 * i, str(rows[i][j]), r=0.3, color=ENERGY if here else WAY)
        rect(c, 8.1, y - 0.2, 12.1, y + 2.15)
        for u in range(20):
            for v in range(11):
                c.circle((8.35 + 0.184 * u, y + 0.02 + 0.194 * v), 0.022, color=GREY, width=0.3, fill="white")
        for u, v in ((3, 8), (9, 3), (14, 9), (17, 2)):
            disc(c, 8.35 + 0.184 * u, y + 0.02 + 0.194 * v, r=0.12)
    for x, s, color in ((3.3, "exchange a2 with c3", ENERGY), (10.1, "exchange any two", ENERGY)):
        arrow(c, (x - 2.0, 3.85), (x - 2.0, 3.25), width=1.5, color=color)
        words(c, x - 1.75, 3.55, s, pos="right", size=SMALL)
    words(c, 3.3, 0.22, "another way", color=ENERGY)
    words(c, 10.1, 0.22, "the same way")
