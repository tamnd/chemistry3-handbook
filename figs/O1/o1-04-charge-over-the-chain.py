"""O1, Chapter 4, fig:psh-charge-chain. The charge at one end of the ion, and the other drawing with the charge at the other end."""

from _o1_04 import page, state, step, words

from chb.figlib import FULL, figure

H = 3.35


@figure("o1-04-charge-over-the-chain", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Two drawings of one half of the dye without its proton, joined by a double-headed arrow. In the upper one the "
            "minus sign is at the oxygen atom on the ring, and five curved arrows lead from there over the ring and the "
            "chain. In the lower one the minus sign is at the oxygen atom at the far end of the chain.")
def charge_over_the_chain(c):
    page(c, FULL, H)
    m = step("half-of-curcumin-and-hydroxide")
    state(c, m, 2, 1.6, 6.3, bond=1.25)
    c.path([(6.7, 4.55), (6.7, 3.75)], color="ink", width=0.8, arrow="<->")
    state(c, m, 3, 1.6, 2.0, bond=1.25)
    words(c, 7.0, 4.15, "two drawings of one ion", "mutedtext", "right")
