"""P4, Chapter 4, fig:ste-summary. From the steps to the sum, the table and the law, and the broken way back."""

from _p4_04 import BACK, FORWARD, FULL, HIDDEN, card, ce, page, step, table, tint

from chb.figlib import figure


@figure("p4-04-summary-steps", size=(FULL, 2.75), kind="mechanism",
        alt="Left two steps in frames, A to I and back, and I with B to P. Arrows go from them to three cards: the sum, A and B give P; the table with the numbers of each step; and the rate equations. A card at the bottom says that k1 divided by k-1 is K. From the measured law a "
            "broken red arrow goes back to the steps, with a question mark.")
def summary(c):
    page(c, FULL, 2.75)
    c.text((2.3, 6.6), "steps, in frames", pos="center", color=FORWARD)
    step(c, 0.1, 5.35, 4.4, 0.8, 1, "A <=> I", r"k_1,\ k_{-1}")
    step(c, 0.1, 4.3, 4.4, 0.8, 2, "I + B -> P", "k_2")
    card(c, 0.1, 2.5, 4.5, 3.6, FORWARD, tint(FORWARD, 0.94))
    c.label((2.3, 3.05), r"\text{at rest:}\quad \frac{k_1}{k_{-1}} = K", pos="center")
    c.arrow((2.3, 4.2), (2.3, 3.68), color=FORWARD, width=1.2)
    c.arrow((4.65, 5.75), (6.1, 6.25), color=FORWARD, width=1.2)
    c.text((6.3, 6.35), "sum:", pos="right", gap=0, color="muted")
    c.label((7.5, 6.35), ce("A + B -> P"), pos="right", gap=0)
    c.arrow((4.65, 5.1), (6.1, 4.75), color=FORWARD, width=1.2)
    rows = ((r"\mathrm{A}", (-1, 1, 0)), (r"\mathrm{I}", (1, -1, -1)), (r"\mathrm{P}", (0, 0, 1)))
    table(c, 6.3, 5.85, (r"k_1[\mathrm{A}]", r"k_{-1}[\mathrm{I}]", r"k_2[\mathrm{I}][\mathrm{B}]"), rows, first=1.1, cw=1.85, rh=0.6, colors={1: HIDDEN})
    c.arrow((9.6, 3.35), (9.6, 2.8), color=FORWARD, width=1.2)
    c.label((9.6, 2.35), r"\frac{\mathrm{d}[\mathrm{I}]}{\mathrm{d}t} = k_1[\mathrm{A}] - k_{-1}[\mathrm{I}] - k_2[\mathrm{I}][\mathrm{B}]", pos="center")
    c.arrow((9.6, 1.85), (9.6, 1.2), color=FORWARD, width=1.2)
    card(c, 6.3, 0.2, 12.9, 1.1, "muted")
    c.text((9.6, 0.65), "a rate law, to compare with the measured one", pos="center")
    c.path([(6.15, 0.65), (2.3, 0.65), (2.3, 2.35)], color=BACK, width=1.4, dash="dashed", arrow="->")
    c.circle((4.2, 0.65), 0.3, n=36, color=BACK, width=1.0, fill="white")
    c.text((4.2, 0.65), "?", pos="center", color=BACK)
