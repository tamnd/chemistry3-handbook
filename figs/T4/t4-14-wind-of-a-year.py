"""T4, Chapter 14, fig:rtk-wind-of-a-year. The rings of the invented town with a rose of its winds. The rose is a count of hours and no forecast."""

from _t4_14 import AIR, BACK, FULL, GREY, arrow, figure, layer, lot, page, plant, rings, rose, says, words


@figure("t4-14-wind-of-a-year", size=(FULL, 3.0), kind="drawing",
        alt="Left, a rose of winds with eight petals. The longest points to the southwest with 27 percent of the hours, the shortest to the northeast with 6. Right, the three rings round a plant, equally wide on all sides, with an arrow for the wind that comes most often. Houses to the northeast lie in this wind.")
def views(c):
    page(c, FULL, 3.0)
    x, y = 3.0, 4.0
    for p in (10, 20):
        c.circle((x, y), 0.095 * p, color=GREY, width=0.6, dash="dotted", layer=BACK)
    rose(c, x, y, 0.095)
    words(c, 4.5, 5.75, r"20 \%", colour="mutedtext")
    for name, dx, dy in (("N", 0, 2.9), ("E", 2.75, 0), ("S", 0, -2.9), ("W", -2.75, 0)):
        words(c, x + dx, y + dy, name)
    words(c, 0.75, 1.35, r"27 \%", colour=AIR)
    c.path([(0.95, 1.6), (1.35, 2.15)], color=AIR, width=0.8)
    words(c, 3.0, 0.45, "where the wind comes from")
    rings(c, 9.6, 4.0, 1.55, names=False)
    plant(c, 9.6, 3.85, 0.6)
    arrow(c, [(6.7, 1.1), (8.0, 2.4)], "mass", colour=AIR, width=2.4)
    arrow(c, [(10.9, 5.3), (12.4, 6.8)], "mass", colour=AIR, width=2.4)
    lot(c, (11.35, 11.85), (4.75, 5.25), 0.32)
    lot(c, (7.2, 7.65), (4.3, 5.0), 0.32)
    words(c, 9.6, 0.45, "the rings do not know the wind")
    says(c, 13.4, 7.3, "invented")
