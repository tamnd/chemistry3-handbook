"""O1, Chapter 11, fig:cjg-chain. The ethynide ion takes the place of bromide at a primary carbon, and the chain grows by two atoms."""

from _o1_11 import page, state, step, under, way

from chb.figlib import FULL, figure

H = 1.45


@figure("o1-11-chain-gets-longer", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="The ethynide ion with an arrow from its lone pair to the carbon atom of bromoethane that holds bromine, and an arrow from the "
            "C-Br bond to bromine. Then but-1-yne and the bromide ion.")
def chain(c):
    page(c, FULL, H)
    m = step("ethynide-and-bromoethane")
    d, _ = state(c, m, 1, 0.3, 1.75, bond=1.0)
    under(c, d, "ethynide ion and bromoethane", 0.45)
    x = way(c, d.box[2] + 0.3, 1.6, 0.9)
    e, _ = state(c, m, 2, x + 0.3, 1.75, bond=1.0)
    under(c, e, "but-1-yne and bromide ion", 0.45)
