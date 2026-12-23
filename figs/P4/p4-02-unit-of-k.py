"""P4, Chapter 2, fig:fad-unit-of-k. The unit of the rate constant for five orders."""

from _p4_02 import COLOUR, FULL, NAME, card, page, tint

from chb.figlib import figure

UNITS = ((0, r"\frac{\mathrm{mol}}{\mathrm{L\;s}}", "mol/L"), (0.5, r"\frac{\mathrm{mol}^{1/2}}{\mathrm{L}^{1/2}\,\mathrm{s}}", "a root of it"),
         (1, r"\frac{1}{\mathrm{s}}", "nothing"), (1.5, r"\frac{\mathrm{L}^{1/2}}{\mathrm{mol}^{1/2}\,\mathrm{s}}", "one over the root"),
         (2, r"\frac{\mathrm{L}}{\mathrm{mol\;s}}", "one over mol/L"))


@figure("p4-02-unit-of-k", size=(FULL, 1.55), kind="graph",
        alt="Five cards with the unit of k. Order 0: mol over litre and second. Order one half: the root of mol over the root of litre, over second. "
            "Order 1: one over second. Order three halves: the root of litre over the root of mol, over second. Order 2: litre over mol and second. "
            "Between two cards stands an arrow.")
def units(c):
    page(c, FULL, 1.55)
    for i, (n, u, words) in enumerate(UNITS):
        x = 1.3 + 2.72 * i
        card(c, x - 1.12, 1.0, x + 1.12, 3.75, COLOUR[n], tint(COLOUR[n], 0.93))
        c.label((x, 3.35), "\\text{order }" + NAME[n], pos="center", color=COLOUR[n])
        c.label((x, 2.05), u, pos="center")
        c.text((x, 0.55), words, pos="center", color="muted")
        if i:
            c.arrow((x - 1.55, 2.3), (x - 1.17, 2.3), color="muted", width=0.9)
