"""O1, Chapter 4, fig:psh-relay. A relay of protons: the acid gives one, and hydroxide gets another one."""

from _o1_04 import page, state, step, words

from chb.figlib import FULL, figure

H = 2.75


@figure("o1-04-relay-in-water", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Ethanoic acid, a water molecule and a hydroxide ion in a row, with four arrows: from the oxygen atom of water to "
            "the hydrogen atom of the acid, from the old line of this atom to its oxygen, from hydroxide to a hydrogen atom "
            "of water, and from its line to the oxygen atom of water. Below: the ethanoate ion and two water molecules.")
def relay_in_water(c):
    page(c, FULL, H)
    m = step("ethanoic-acid-water-hydroxide")
    state(c, m, 1, 1.6, 4.9, bond=1.05, letters=(1,))
    c.path([(6.3, 3.55), (6.3, 2.75)], color="ink", width=0.8, arrow="->")
    state(c, m, 2, 1.6, 1.35, bond=1.05, letters=(1,))
    words(c, 6.6, 3.15, "four arrows, one step", "mutedtext", "right")
