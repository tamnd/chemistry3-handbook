"""O1, Chapter 10, fig:alk-water-joins. The bridged ion of 2-methylpropene opens with water: the three states of the record."""

from _o1_10 import GREY, POOR, page, state, step, way, words

from chb.figlib import FULL, figure

H = 3.4


@figure("o1-10-water-joins-in", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Three states. First, the ring of two carbon atoms and bromine with a plus sign; the bond to the carbon atom with two groups CH3 is marked as longer. Water comes from "
            "below to this carbon atom, and the pair of the marked bond goes to bromine. Second, the group OH2 with a plus sign gives a proton to another "
            "molecule of water. Third, bromine at the end of the chain and OH on the branched carbon atom.")
def water(c):
    page(c, FULL, H)
    m = step("bridge-of-2-methylpropene-and-water")
    assert len({s.mol.charge for s in m.states}) == 1
    show = (1, 2, 3, 4)
    d, at = state(c, m, 1, 1.0, 6.35, bond=0.92, letters=show)
    p = (at(2) + at(5)) / 2
    words(c, p[0] - 1.05, p[1] + 0.55, "longer, weaker", POOR)
    way(c, 5.7, 6.5, 0.9)
    words(c, 6.15, 6.85, "water in")
    state(c, m, 2, 7.5, 6.35, bond=0.92, letters=show)
    way(c, 1.2, 1.9, 1.0)
    words(c, 1.7, 2.25, "proton out")
    state(c, m, 3, 3.2, 1.9, bond=0.92, letters=show)
    words(c, 10.6, 2.35, "Br at the end,", GREY)
    words(c, 10.6, 1.9, "OH at the place of", GREY)
    words(c, 10.6, 1.45, "the better cation", GREY)
