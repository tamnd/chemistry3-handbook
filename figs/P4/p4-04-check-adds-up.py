"""P4, Chapter 4, fig:ste-check-adds-up. Three steps with invented substances and an equation that does not follow from them."""

from _p4_04 import WIDE, ce, page, step

from chb.figlib import figure


@figure("p4-04-check-adds-up", size=(WIDE, 1.85), kind="mechanism",
        alt="Three steps in frames: A and S give I. I and B give J and D. J gives S and E. Under a line stands the equation A and 2 B give D and E, with a question "
            "mark.")
def adds_up(c):
    page(c, WIDE, 1.85)
    for i, line in enumerate(("A + S -> I", "I + B -> J + D", "J -> S + E")):
        step(c, 2.0, 3.7 - 0.95 * i, 6.8, 0.75, i + 1, line)
    c.segment((2.0, 1.45), (8.8, 1.45), width=0.9)
    c.label((5.75, 0.8), ce("A + 2B -> D + E") + r"\quad ?", pos="center")
