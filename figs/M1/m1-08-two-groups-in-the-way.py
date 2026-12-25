"""M1, Chapter 8, fig:cei-two-groups. Styrene and alpha-methylstyrene with their repeat units and ceilings."""

from _m1_08 import CEILING, FULL, W, figure, page, panel, repeat, shape, words

assert (CEILING["styrene"], CEILING["α-methylstyrene"]) == (395, 66)


@figure("m1-08-two-groups-in-the-way", size=(FULL, 2.15), kind="structure",
        alt="Left, styrene and its repeat unit: the second carbon atom carries a benzene ring. Right, alpha-methylstyrene and its repeat unit: the same atom carries a benzene ring and a methyl group.")
def f(c):
    page(c, FULL, 2.15)
    for x0, name, swap in ((0.1, "styrene", False), (W / 2 + 0.05, "alpha-methylstyrene", True)):
        panel(c, x0 + 0.05, 0.1, x0 + W / 2 - 0.15, 5.35)
        mid = x0 + W / 4
        words(c, mid, 4.95, name.replace("alpha-", "α-"))
        shape(c, name, x0 + 1.45, 2.75)
        c.arrow((x0 + 2.65, 2.75), (x0 + 3.45, 2.75), color="ink", width=1.2)
        repeat(c, name, x0 + 4.85, 1.75, swap=swap)
        words(c, x0 + 1.45, 0.6, "monomer", "mutedtext")
        words(c, x0 + 4.85, 0.6, "unit", "mutedtext")
