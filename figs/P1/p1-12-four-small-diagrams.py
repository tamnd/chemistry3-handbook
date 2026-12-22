"""P1, Chapter 12, fig:mag-four-small-diagrams. One diagram, filled with one, two, three and four electrons."""

from _p1_12 import pair_of_levels

from chb.figlib import FULL, figure

CASES = ((r"\mathrm{H_2^+}", "u", "", "u", "", r"\tfrac12"), (r"\mathrm{H_2}", "u", "d", "ud", "", "1"),
         (r"\mathrm{He_2^+}", "ud", "u", "ud", "u", r"\tfrac12"), (r"\mathrm{He_2}", "ud", "ud", "ud", "ud", "0"))


@figure("p1-12-four-small-diagrams", size=(FULL, 1.95), kind="energy-profile",
        alt="Four level diagrams of the same form. H2 plus has one electron in the lower level, order one half. H2 has two "
            "there, order 1. He2 plus has two there and one in the upper level, order one half. He2 has two in each, "
            "order 0.")
def four(c):
    c.fixed = 1.0
    for i, (name, left, right, low, high, order) in enumerate(CASES):
        x = 3.45 * i
        n = len(left + right)
        assert n == len(low + high) == i + 1
        assert (len(low) - len(high)) / 2 == {r"\tfrac12": 0.5, "1": 1, "0": 0}[order]
        pair_of_levels(c, x, 0, 0.95, 1.2, left, right, low, high, wide=1.12, half=0.36, names=False, size=0.46)
        c.label((x, 1.75), name, pos="above", gap=1)
        c.label((x, -1.4), rf"\text{{order}}\ {order}", pos="below", gap=2)
    c.label((0.36, 1.2), r"\sigma^*", pos="right", gap=3, color="ink", size="footnotesize")
    c.label((0.36, -0.95), r"\sigma", pos="right", gap=3, color="ink", size="footnotesize")
