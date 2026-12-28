"""T4, Chapter 5: the wrong idea that all fertilizer becomes food"""

from _t4_05 import bag, band, cross, figure, FULL, GONE, GREY, NITROGEN, page, plate, RIGHT, says, tint, water, words, WRONG

H = 2.95


@figure("t4-05-error-all-into-food", size=(FULL, H), kind="drawing",
        alt="On the left the wrong idea: a hundred atoms go from the bag to the plate in one arrow. On the right a count: 20 get to the plate, 14 are lost in the animal, 11 in mill, shop and kitchen, and 55 are in the soil, in water or in the air.")
def f(c):
    page(c, FULL, H)
    k = 0.024
    words(c, 3.0, 6.9, "the idea", colour=WRONG)
    words(c, 10.0, 6.9, "a model with counted shares", colour=RIGHT)
    c.segment((6.3, 1.1), (6.3, 6.9), color=tint(GREY, 0.5), width=0.8)
    band(c, (1.5, 4.0), (4.5, 4.0), 100 * k, NITROGEN)
    words(c, 0.9, 4.0, "bag")
    words(c, 3.0, 4.0, "100")
    plate(c, 5.3, 3.8, 1.2)
    cross(c, 3.0, 2.0, 0.22)
    words(c, 6.9, 4.4, "bag")
    ends = (("plate", 20, 5.9, RIGHT), ("lost in the animal", 14, 5.05, GONE), ("lost in mill, shop, kitchen", 11, 4.2, GONE), ("in soil, water and air", 55, 2.6, GONE))
    assert sum(e[1] for e in ends) == 100
    top = 4.4 + 50 * k
    for name, many, y, ink in ends:
        band(c, (7.4, top - many * k / 2), (9.4, y), many * k, ink)
        words(c, 9.55, y, f"{many} {name}", pos="right", colour=ink)
        top -= many * k
    says(c, 13.4, 0.5, "model: half eaten as bread, half given to chickens")
