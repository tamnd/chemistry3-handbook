"""E3, Chapter 12, fig:mbc-three-views. Yoghurt as you notice it, as the molecules make it and as we write it."""

from _e3_12 import (
    ACID,
    CURD,
    FULL,
    GREY,
    PROTEIN,
    WATER,
    arrow,
    atom,
    casein,
    drop,
    figure,
    jar,
    page,
    panel,
    words,
)


@figure("e3-12-three-views-yoghurt", size=(FULL, 2.7), aspect="auto", kind="three-views",
        alt="Three panels. Left, a jar of yoghurt in which a spoon stands. In the middle, casein balls hold on to each other in a "
            "net with water between them. Right, lactose and water give four lactic acids, and the pH falls from 6.6 to 4.5.")
def three_views_yoghurt(c):
    page(c, FULL, 2.7)
    for k, name in enumerate(("what you notice", "what the molecules do", "how we write it")):
        a, b = ((0.15, 3.65), (3.95, 8.75), (9.05, 13.3))[k]
        panel(c, a, 0.2, b, 6.05)
        words(c, (a + b) / 2, 6.42, name)
    jar(c, 1.9, 1.5, 2.1, 2.4, 0.85, CURD, lid=False)
    c.path([(1.95, 2.6), (2.45, 5.0)], color=GREY, width=3.0)
    c.circle((2.48, 5.15), 0.2, fill="#D1D5DB", color=GREY, width=1.2)
    words(c, 1.9, 0.75, "thick and sour")
    net = ((4.55, 4.9), (5.25, 4.55), (5.6, 3.85), (5.15, 3.2), (5.6, 2.5), (6.35, 2.2), (6.35, 4.0), (7.05, 4.35), (7.6, 4.9), (7.55, 3.75), (7.75, 3.0), (7.1, 2.55), (4.5, 2.75), (8.2, 2.4))
    for x, y in net:
        casein(c, x, y, 0.37, "none")
    for x, y in ((6.2, 5.0), (6.55, 3.05), (4.55, 3.95), (8.25, 3.6), (4.95, 1.75), (7.4, 1.75)):
        drop(c, x, y, 0.13)
    words(c, 6.35, 5.65, "a net of casein", color=PROTEIN)
    words(c, 6.35, 0.75, "water is caught in it", color=WATER)
    atom(c, 11.17, 5.2, r"C_{12}H_{22}O_{11} + H_2O")
    arrow(c, (11.17, 4.8), (11.17, 4.0))
    atom(c, 11.17, 3.6, r"4\;C_3H_6O_3", ACID)
    words(c, 11.17, 3.05, "lactic acid", color=ACID)
    words(c, 11.17, 1.95, "pH 6.6 to pH 4.5")
    words(c, 11.17, 0.75, "10 g of acid in a litre", color="mutedtext")
