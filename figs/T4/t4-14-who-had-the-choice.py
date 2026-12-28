"""T4, Chapter 14, fig:rtk-who-had-the-choice. Two ways for a family to end beside a plant."""

from _t4_14 import BACK, FULL, GONE, GREY, HOUSE, MASS, WRONG, figure, house, layer, page, peg, plant, row, tint, words


@figure("t4-14-who-had-the-choice", size=(FULL, 3.0), kind="drawing",
        alt="Two rows of three pictures. In the upper row a house stands alone, then a plant is planned beside it, then the plant stands there and nobody wants to buy the house. In the lower row a plant stands alone, then cheap houses are built beside it, then a family with little money moves in.")
def views(c):
    page(c, FULL, 3.0)
    for j, (texts, y) in enumerate(((("The house is there first.", "A plant is planned.", "Nobody buys the house now."), 4.1), (("The plant is there first.", "Rents beside it are low.", "A family moves in."), 0.35))):
        for i, t in enumerate(texts):
            x = 0.1 + 4.52 * i
            c.rounded_rect(x, y, x + 4.32, y + 3.3, 0.15, color=GREY, width=0.9, fill=tint(GREY, 0.95), layer=BACK)
            row(c, x + 0.25, x + 4.07, y + 1.1, "ink")
            words(c, x + 2.16, y + 0.5, t)
            if j == 0:
                house(c, x + 0.95, y + 1.1, 0.9)
                if i == 1:
                    c.polygon([(x + 2.4, y + 1.1), (x + 3.8, y + 1.1), (x + 3.8, y + 2.2), (x + 2.4, y + 2.2)], color=MASS, width=1.2, dash="dashed")
                    words(c, x + 3.1, y + 1.65, "plan", colour=MASS)
                if i == 2:
                    plant(c, x + 3.05, y + 1.1, 1.2)
                    words(c, x + 0.95, y + 2.5, "for sale", colour=WRONG)
            else:
                plant(c, x + 3.05, y + 1.1, 1.2)
                if i:
                    house(c, x + 0.6, y + 1.1, 0.7)
                if i == 1:
                    house(c, x + 1.45, y + 1.1, 0.7)
                if i == 1:
                    words(c, x + 1.0, y + 2.35, "low rent", colour=GONE)
                if i == 2:
                    peg(c, x + 1.25, y + 1.1, 0.85, HOUSE)
                    peg(c, x + 1.68, y + 1.1, 0.6, HOUSE)
