"""E3, Chapter 7, fig:oil-three-views. Rancid oil as you notice it, as the molecules do it and as we write it."""

from _e3_07 import FULL, GREY, OXY, atom, bent, bond, bottle, chain, figure, math, molecules, oxygen, page, panel, words


@figure("e3-07-three-views-rancid", size=(FULL, 2.75), aspect="auto", kind="three-views",
        alt="Three panels. Left, a half-empty bottle with waves of a smell above it. In the middle, chains with a molecule of "
            "oxygen at one of them and an OOH group on another one. Right, the two steps of the chain in symbols.")
def three_views(c):
    page(c, FULL, 2.75)
    for k, name in enumerate(("what you notice", "what the molecules do", "how we write it")):
        a, b = ((0.15, 3.65), (3.95, 8.55), (8.85, 13.3))[k]
        panel(c, a, 0.2, b, 6.2)
        words(c, (a + b) / 2, 6.55, name)
    bottle(c, 1.9, 1.6, h=2.5, w=1.1, full=0.55, cap="white")
    for s in (-0.42, 0.0, 0.42):
        c.path([(1.9 + s + 0.09 * math.sin(6 * t / 10), 4.55 + 0.1 * t) for t in range(11)], color=GREY, width=1.2)
    words(c, 1.9, 0.7, "a smell of old paint")
    for y, x in ((5.35, 4.4), (4.1, 4.5), (2.0, 4.35)):
        chain(c, x, y, n=11, step=0.34)
    oxygen(c, 6.2, 4.75, 0.15)
    oxygen(c, 7.9, 4.7, 0.15, 70)
    oxygen(c, 7.6, 3.4, 0.15, -30)
    bond(c, (6.05, 2.02), (6.05, 2.62))
    atom(c, 6.32, 2.85, "OOH", OXY)
    words(c, 6.25, 0.7, "oxygen on the chains")
    atom(c, 11.07, 5.1, r"R{\bullet} + O_2 \rightarrow ROO{\bullet}")
    atom(c, 11.07, 3.9, r"ROO{\bullet} + RH")
    atom(c, 11.07, 3.35, r"\rightarrow ROOH + R{\bullet}")
    bent(c, (9.25, 3.6), (9.25, 4.85), 0.0, GREY)
    words(c, 11.07, 2.2, "R• comes back", color="mutedtext")
    words(c, 11.07, 0.7, "a chain reaction")
