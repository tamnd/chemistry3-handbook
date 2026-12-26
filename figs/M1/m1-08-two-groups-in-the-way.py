"""M1, Chapter 8, fig:cei-two-groups. Styrene and alpha-methylstyrene with their repeat units and ceilings."""

from _m1_08 import CEILING, FULL, W, figure, page, panel, repeat, shape, words

assert (CEILING["styrene"], CEILING["α-methylstyrene"]) == (395, 66)


@figure("m1-08-two-groups-in-the-way", size=(FULL, 2.0), kind="structure",
        alt="Left, styrene and its repeat unit: the second carbon atom carries a benzene ring. Right, alpha-methylstyrene and its repeat unit: the same atom carries a benzene ring and a methyl group.")
def f(c):
    page(c, FULL, 2.0)
    for x0, name, swap in ((0.1, "styrene", False), (W / 2 + 0.05, "alpha-methylstyrene", True)):
        panel(c, x0 + 0.05, 0.1, x0 + W / 2 - 0.15, 4.98)
        mid = x0 + W / 4
        words(c, mid, 4.6, name.replace("alpha-", "α-"))
        shape(c, name, x0 + 1.4, 2.75, bond=0.56)
        c.arrow((x0 + 2.7, 2.75), (x0 + 3.3, 2.75), color="ink", width=1.2)
        repeat(c, name, x0 + 4.75, 1.85, swap=swap, bond=0.56, tail=1.25 if swap else 0.85)
        words(c, x0 + 1.4, 0.6, "monomer", "mutedtext")
        words(c, x0 + 4.75, 0.6, "unit", "mutedtext")
