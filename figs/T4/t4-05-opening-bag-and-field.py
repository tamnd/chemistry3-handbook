"""T4, Chapter 5: the opening figure"""

from _t4_05 import arrow, BACK, bag, figure, FULL, GONE, ground, NITROGEN, page, plants, plate, RIGHT, says, SKY, SOIL, tint, water, words

H = 2.6


@figure("t4-05-opening-bag-and-field", size=(FULL, H), kind="drawing",
        alt="A bag with the numbers 15-15-15 stands beside a field of wheat. Four arrows: from the bag to the field, from the field to a plate with bread, from the field up into the air, and through the soil into a river.")
def f(c):
    page(c, FULL, H)
    ground(c, 0.1, 13.3, 2.0)
    c.polygon([(0.1, 0.9), (9.1, 0.9), (9.1, 2.0), (0.1, 2.0)], fill=tint(SOIL, 0.75), color=None, layer=BACK)
    water(c, 9.1, 0.9, 13.3, 1.75, SKY, 0.7)
    c.path([(9.1, 2.0), (9.35, 1.75), (13.3, 1.75)], color=SKY, width=1.2)
    bag(c, 1.35, 2.0, 1.7, 2.3, ["15-15-15"], NITROGEN, title="50 kg")
    plants(c, 4.0, 8.4, 2.0, 1.25)
    plate(c, 11.7, 4.9, 2.2)
    arrow(c, [(2.4, 3.0), (3.75, 2.6)])
    arrow(c, [(6.4, 3.55), (8.3, 4.9), (10.4, 5.2)], colour=RIGHT, width=2.0)
    arrow(c, [(7.2, 1.7), (8.3, 1.3), (10.2, 1.3)], "gone", width=1.6)
    arrow(c, [(4.6, 3.6), (4.6, 5.9)], "gone", width=1.6)
    words(c, 1.35, 5.0, "a bag")
    words(c, 6.0, 1.4, "a field")
    words(c, 11.9, 1.3, "a river")
    words(c, 11.7, 6.05, "a plate")
    words(c, 4.4, 5.6, "into the air", pos="left", colour=GONE)
    words(c, 8.1, 5.35, "bread", colour=RIGHT)
    says(c, 13.3, 0.4, "drawn as an idea, not to scale")
