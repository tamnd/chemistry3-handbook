"""T4, Chapter 14, fig:rtk-less-is-the-first-layer. Three ways to make the danger itself smaller: less, further away, something else."""

from _t4_14 import BACK, FILL, FULL, GREY, MASS, WATER, arrow, cross, figure, house, layer, page, row, tint, words


def tank(c, x, y, w, h, colour=MASS):
    c.rounded_rect(x - w / 2, y, x + w / 2, y + h, 0.12, color=colour, width=1.2, fill=tint(colour, 0.75), layer=FILL)


@figure("t4-14-less-is-the-first-layer", size=(FULL, 2.5), kind="drawing",
        alt="Three panels. Store less: a small tank in place of a large one. Store it further away: the tank stands far from the house. Use something else: a tank with a poisonous gas is crossed out, and a drum with a salt solution takes its place.")
def views(c):
    page(c, FULL, 2.5)
    for i, title in enumerate(("Store less", "Store it further away", "Use something else")):
        x = 0.1 + 4.5 * i
        c.rounded_rect(x, 0.1, x + 4.35, 6.2, 0.15, color=GREY, width=0.9, fill=tint(GREY, 0.95), layer=BACK)
        words(c, x + 2.17, 5.8, title)
        row(c, x + 0.25, x + 4.1, 1.5, "ink")
    tank(c, 1.35, 1.5, 1.6, 2.8, GREY)
    cross(c, 1.35, 2.9, 0.35)
    tank(c, 3.4, 1.5, 0.75, 1.1)
    words(c, 2.27, 0.75, ["What is not there", "cannot get out."])
    tank(c, 5.4, 1.5, 0.9, 1.7)
    house(c, 8.35, 1.5, 0.8)
    c.path([(6.1, 2.1), (7.75, 2.1)], color="ink", width=1.0, arrow="<->")
    words(c, 6.92, 2.5, "distance")
    words(c, 6.77, 0.75, ["Works also when", "the alarm is silent."])
    tank(c, 10.35, 1.5, 1.2, 2.2, GREY)
    words(c, 10.35, 4.1, ["poisonous", "gas"], colour="mutedtext")
    cross(c, 10.35, 2.6, 0.32)
    tank(c, 12.3, 1.5, 0.9, 1.1, WATER)
    words(c, 12.3, 3.2, ["a salt in", "water"])
    words(c, 11.27, 0.75, ["Can bring a new", "danger. Look twice."])
