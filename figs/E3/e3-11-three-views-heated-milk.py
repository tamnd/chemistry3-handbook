"""E3, Chapter 11, fig:hur-three-views. Heated milk: the shop, a protein of the cell, the formula."""

from _e3_11 import COLD, FULL, GREY, HEAT, PROTEIN, carton, figure, math, page, panel, words


@figure("e3-11-three-views-heated-milk", size=(FULL, 2.75), aspect="auto", kind="three-views",
        alt="Three panels. Left, two cartons of milk, one from the cold and one from the warm shelf. In the middle, a protein of a "
            "cell as a tight ball, an arrow with the word heat, and the same chain unfolded. Right, the formula: the logarithm "
            "of N over N zero is minus t over D.")
def three_views(c):
    page(c, FULL, 2.75)
    spans = ((0.15, 3.85), (4.15, 8.6), (8.9, 13.3))
    for (a, b), name, under in zip(spans, ("what the shop sells", "what the molecules do", "how we write it"), ("milk that keeps", "a protein of a cell unfolds", "a tenth is left after each $D$"), strict=True):
        panel(c, a, 0.2, b, 6.2)
        words(c, (a + b) / 2, 6.55, name)
        words(c, (a + b) / 2, 0.7, under)
    carton(c, 1.15, 2.2, 1.0, 1.7, COLD)
    carton(c, 2.85, 2.2, 1.0, 1.7, HEAT)
    words(c, 1.15, 1.7, "cold shelf")
    words(c, 2.85, 1.7, "warm shelf")
    ball = [(6.37 + 0.62 * math.cos(t) * (0.55 + 0.45 * math.cos(2.7 * t)), 5.0 + 0.62 * math.sin(t) * (0.55 + 0.45 * math.cos(2.7 * t))) for t in (k * 0.1 for k in range(230))]
    c.path(ball, color=PROTEIN, width=1.8)
    c.arrow((6.37, 4.1), (6.37, 3.0), color=HEAT, width=1.8)
    words(c, 6.55, 3.55, "heat", pos="right", color=HEAT)
    c.path([(4.7 + 0.05 * k, 2.35 + 0.2 * math.sin(k * 0.27) + 0.12 * math.sin(k * 0.61)) for k in range(68)], color=PROTEIN, width=1.8)
    words(c, 6.37, 1.55, "no longer a tool", color="mutedtext")
    c.text((11.1, 4.3), r"$\displaystyle \log_{10}\frac{N}{N_0} = -\frac{t}{D}$", pos="center", gap=0)
    words(c, 11.1, 2.9, "$N$ cells are left,", color=GREY)
    words(c, 11.1, 2.4, "$N_0$ were there at the start", color=GREY)
