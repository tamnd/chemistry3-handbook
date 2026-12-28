"""T4, Chapter 14, fig:rtk-check-where-the-school. Check question: three places for a school on the invented map."""

from _t4_14 import AIR, FULL, GONE, RIGHT, WRONG, arrow, figure, land, lot, page, place, plant, rings, says, words


@figure("t4-14-check-where-the-school", size=(FULL, 2.9), kind="map",
        alt="The invented town with a plant and three rings. Place A lies in the middle zone, close to most homes. Place B lies in the outer zone in the northeast, where the wind goes most often. Place C lies in the outer zone in the west, and no river is between it and the homes. A river runs on the right, and an arrow shows the wind from the southwest.")
def views(c):
    page(c, FULL, 2.9)
    land(c, 0.2, 0.3, 9.3, 7.2)
    rings(c, 4.6, 3.75, 1.62, names=False)
    plant(c, 4.6, 3.6, 0.6)
    lot(c, (1.0, 1.5, 2.0), (5.6, 6.2), 0.3)
    lot(c, (1.55, 2.05), (2.0, 2.6), 0.3)
    lot(c, (3.5, 5.6, 6.1), (1.5,), 0.3)
    place(c, 3.35, 3.95, "A", WRONG)
    place(c, 6.55, 5.55, "B", GONE)
    place(c, 1.87, 4.15, "C", RIGHT)
    arrow(c, [(0.6, 0.6), (1.45, 1.3)], "mass", colour=AIR, width=2.4)
    arrow(c, [(9.7, 1.3), (10.2, 1.75)], "mass", colour=AIR, width=2.0)
    words(c, 10.35, 1.5, r"wind, 27 \% of hours", pos="right", colour=AIR)
    for i, (name, what, col) in enumerate((("A", ["750 m away,", "a short way to school"], WRONG), ("B", ["1,650 m away,", "beside the bus"], GONE), ("C", ["1,700 m away,", "a longer way"], RIGHT))):
        y = 6.4 - 1.5 * i
        place(c, 9.9, y, name, col)
        words(c, 10.35, y - 0.2, what, pos="right")
    says(c, 13.4, 0.7, "invented")
