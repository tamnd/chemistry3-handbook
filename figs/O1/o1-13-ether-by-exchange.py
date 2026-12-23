"""O1, Chapter 13, fig:oxy-ether-by-exchange. Ethoxide and bromomethane, from the record of the mechanism."""

from _o1_13 import page, state, step, way, words

from chb.figlib import FULL, figure

H = 1.35
M = step("ethoxide-and-bromomethane")


@figure("o1-13-ether-by-exchange", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="A lone pair of the oxygen atom of an ethoxide ion goes to the carbon atom of bromomethane, and the pair of the bond between carbon and bromine goes to bromine. The "
            "products are methoxyethane and a bromide ion.")
def ether_by_exchange(c):
    page(c, FULL, H)
    d, _ = state(c, M, 1, 0.5, 2.0, bond=0.9)
    x = way(c, d.box[2] + 0.35, 2.0, 1.0)
    e, _ = state(c, M, 2, x + 0.4, 2.0, bond=0.9)
    words(c, (d.box[0] + d.box[2]) / 2, 0.4, "alkoxide and partner", "mutedtext")
    words(c, (e.box[0] + e.box[2]) / 2, 0.4, "ether and bromide ion", "mutedtext")
