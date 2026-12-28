"""T4, Chapter 5: the way of a hundred nitrogen atoms to bread and to meat"""

from _t4_05 import ARRIVE, band, figure, FULL, GONE, harvest, IN_HARVEST, NITROGEN, page, plate, RIGHT, says, words, works

H = 3.4


@figure("t4-05-from-air-to-plate", size=(FULL, H), kind="drawing",
        alt="A stream of a hundred nitrogen atoms from a works to a field. 55 stay in the soil or leave the field, 45 are in the harvest. 11 are lost in mill, shop and kitchen, and 34 arrive as bread. If the harvest goes through an animal, 8.4 arrive as eggs, 8.1 as milk, 6.6 as poultry and 1.3 as beef.")
def f(c):
    page(c, FULL, H)
    k = 0.036
    bread, eaten = IN_HARVEST, ARRIVE["bread"]
    assert round(eaten) == 34 and round(ARRIVE["poultry"], 1) == 6.6
    works(c, 0.35, 5.6, 0.95)
    words(c, 1.2, 5.2, "works")
    words(c, 1.2, 4.75, "100", colour=NITROGEN)
    band(c, (2.3, 5.7), (4.2, 5.7), 100 * k, NITROGEN)
    words(c, 3.2, 5.7, "on the field")
    y = 5.7 + 50 * k
    band(c, (4.2, y - 22.5 * k), (7.6, 6.9), 45 * k, NITROGEN)
    band(c, (4.2, y - 72.5 * k), (6.6, 2.2), 55 * k, GONE)
    words(c, 6.75, 2.2, ["55 stay in the soil", "or leave the field"], pos="right", colour=GONE)
    words(c, 6.5, 7.1, "45 harvest")
    top = 6.9 + 22.5 * k
    band(c, (7.6, top - eaten * k / 2), (11.3, 7.5), eaten * k, RIGHT)
    band(c, (7.6, top - (45 + eaten) * k / 2), (9.3, 5.5), (45 - eaten) * k, GONE)
    words(c, 9.45, 5.5, "11 mill, shop, kitchen", pos="right", colour=GONE)
    plate(c, 12.4, 7.2)
    words(c, 9.8, 7.5, f"{eaten:.0f} bread")
    words(c, 9.7, 4.35, "or first through an animal:", colour="mutedtext")
    for j, (name, share) in enumerate((("eggs", 8.4), ("milk", 8.1), ("poultry", 6.6), ("beef", 1.3))):
        assert round(ARRIVE[name], 1) == share
    words(c, 9.7, 3.75, "eggs 8.4, milk 8.1, poultry 6.6, beef 1.3", colour=RIGHT)
    says(c, 13.3, 0.55, "measured shares, and our round number for the kitchen")
