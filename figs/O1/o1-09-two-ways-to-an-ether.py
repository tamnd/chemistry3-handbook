"""O1, Chapter 9, fig:eli-two-ways. Two plans for 2-ethoxy-2-methylpropane, with the arrows of what happens."""

from _o1_09 import CENTRE, GO, IN, OUT, RIGHT, WRONG, cross, hook, mark, page, put_sk, state, step, way, words

from chb.figlib import FULL, figure

BAD, GOOD = step("ethoxide-and-tertiary-bromide"), step("butoxide-tertiary-and-bromoethane")


@figure("o1-09-two-ways-to-an-ether", size=(FULL, 2.8), kind="mechanism",
        alt="Above, ethoxide takes a proton of 2-bromo-2-methylpropane, the double bond forms and bromide leaves: the product is 2-methylpropene, with a cross. Below, the ion of "
            "2-methylpropan-2-ol gives its pair to the carbon atom of bromoethane and bromide leaves: the product is the ether 2-ethoxy-2-methylpropane, with a hook.")
def two_ways(c):
    page(c, FULL, 2.8)
    state(c, BAD, 1, 0.4, 5.2, bond=0.66)
    way(c, 6.6, 5.2, 1.0)
    put_sk(c, "2-methylpropene", 8.3, 5.2, 0.7)
    words(c, 10.3, 5.42, "mostly an alkene", WRONG, "right")
    words(c, 10.3, 4.95, "and little ether", WRONG, "right")
    cross(c, 10.4, 5.95, 0.17)
    c.segment((0.3, 3.35), (13.0, 3.35), color="light", width=0.8)
    d, at = state(c, GOOD, 1, 0.4, 1.7, bond=0.66)
    way(c, 6.6, 1.7, 1.0)
    put_sk(c, "2-ethoxy-2-methylpropane", 7.95, 1.7, 0.62)
    words(c, 11.2, 1.7, "the ether", RIGHT, "right")
    hook(c, 11.6, 2.35, 0.18)
