"""P4, Chapter 4, fig:ste-check-dead. One measured law and three lists, for a check question."""

from _p4_04 import FULL, card, page, step, tint

from chb.figlib import figure

LISTS = ((("A + B -> P", ""),), (("2A -> A* + A", "slow"), ("A* + B -> P", "fast")), (("A <=> I", "fast"), ("I + B -> P", "slow")))


@figure("p4-04-check-which-one-is-dead", size=(FULL, 1.85), kind="mechanism",
        alt="Over the three lists stands the measured law, the rate is k times A squared. List a: A and B give P in one step. List b: 2 A give an excited A and an A, slow, then the excited A and B give P, fast. List c: A turns into I and back, fast, then I and B "
            "give P, slow.")
def three(c):
    page(c, FULL, 1.85)
    card(c, 3.6, 3.75, 9.8, 4.55, "#F59E0B", tint("#F59E0B", 0.8))
    c.label((6.7, 4.15), r"\text{measured:}\quad r = k\,[\mathrm{A}]^2", pos="center")
    for i, steps in enumerate(LISTS):
        x = 0.1 + 4.5 * i
        c.text((x + 0.25, 3.05), f"({'abc'[i]})", pos="center")
        for k, (line, side) in enumerate(steps):
            step(c, x, 1.8 - 1.05 * k, 4.3, 0.85, k + 1, line, rf"\text{{{side}}}" if side else "")
