"""T4, Chapter 6, opening. Four things, and one of them has the acid in it."""

from _t4_06 import ENERGY, FULL, GREY, MARK, METAL, figure, page, panel, rect, tint, words

H = 2.2


@figure("t4-06-opening-where-is-it", size=(FULL, H), kind="drawing",
        alt="Four small drawings in a row: a loaf of bread, a coil of copper wire, a box of washing powder and a car battery with two poles. Only the battery has a red mark. It says that free sulfuric acid is in it.")
def way(c):
    page(c, FULL, H)
    xs = (1.75, 5.05, 8.35, 11.65)
    for x, name, say in zip(xs, ("bread", "copper wire", "washing powder", "car battery"), (["none inside,", "needed for it"], ["none inside,", "needed for it"], ["none inside,", "needed for it"], ["dilute acid", "inside"])):
        hot = name == "car battery"
        panel(c, x - 1.55, 0.1, x + 1.55, 5.45, name, ENERGY if hot else GREY)
        words(c, x, 0.75, say, colour=ENERGY if hot else "ink")
    x = xs[0]                                                                                  # bread
    c.path([(x - 1.1, 2.0), (x + 1.1, 2.0), (x + 1.15, 2.9), (x + 0.9, 3.5), (x + 0.4, 3.7), (x - 0.4, 3.7), (x - 0.9, 3.5), (x - 1.15, 2.9)], closed=True, smooth=False, color="#8F5B00", width=1.4, fill=tint("#B7791F", 0.45))
    for u in (-0.55, 0.0, 0.55):
        c.segment((x + u - 0.15, 3.45), (x + u + 0.15, 2.95), color="#8F5B00", width=1.4)
    x = xs[1]                                                                                  # wire
    for k in range(5):
        c.circle((x, 2.85), 0.42 + 0.14 * k, color="#B45309", width=2.2)
    c.path([(x + 0.95, 2.6), (x + 1.2, 2.2), (x + 0.9, 1.9)], color="#B45309", width=2.2)
    x = xs[2]                                                                                  # box
    rect(c, x - 0.65, 1.9, x + 0.65, 3.9, colour="#1864AB", width=1.3, fill=tint("#1864AB", 0.75))
    c.rounded_rect(x - 0.45, 2.7, x + 0.45, 3.4, 0.1, color="#1864AB", width=0.8, fill="#ffffff", layer=MARK)
    for u, v in ((-0.2, 2.95), (0.05, 3.12), (0.22, 2.92)):
        c.circle((x + u, v), 0.09, color="#1864AB", width=0.8, layer=MARK)
    x = xs[3]                                                                                  # battery
    rect(c, x - 1.1, 1.95, x + 1.1, 3.35, colour="ink", width=1.4, fill=tint(METAL, 0.4))
    for u, sign in ((-0.7, "$-$"), (0.7, "$+$")):
        rect(c, x + u - 0.17, 3.35, x + u + 0.17, 3.7, colour="ink", width=1.1, fill=tint(METAL, 0.1))
        words(c, x + u, 3.05, sign)
    c.polygon([(x, 2.95), (x - 0.42, 2.2), (x + 0.42, 2.2)], fill="#ffffff", color=ENERGY, width=1.6, layer=MARK)
    c.text((x, 2.44), "!", pos="center", color=ENERGY, gap=0)
