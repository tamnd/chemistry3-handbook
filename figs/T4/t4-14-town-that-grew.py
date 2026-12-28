"""T4, Chapter 14, fig:rtk-town-that-grew. The same plant in three years of an invented town. The plant does not move."""

from _t4_14 import BACK, FULL, WRONG, figure, land, layer, lot, page, plant, school, words


@figure("t4-14-town-that-grew", size=(FULL, 2.55), kind="map",
        alt="Three maps of the same invented place. In 1950 the plant stands alone and a village lies far to the left. In 1980 rows of houses reach half of the way. In 2020 houses stand on all sides of the fence and a school stands beside it.")
def views(c):
    page(c, FULL, 2.55)
    for i, year in enumerate((1950, 1980, 2020)):
        x = 0.1 + 4.5 * i
        land(c, x, 0.9, x + 4.35, 5.6, river=False)
        c.circle((x + 3.0, 3.35), 1.05, color=WRONG, width=1.1, dash="dashed", layer=BACK)
        plant(c, x + 3.0, 3.15, 0.75)
        words(c, x + 2.17, 6.05, str(year))
        lot(c, (x + 0.35, x + 0.75), (2.6, 3.1, 3.6), 0.27)
        if i:
            lot(c, (x + 0.35, x + 0.75), (1.3, 1.85, 4.2, 4.75), 0.27)
            lot(c, (x + 1.15, x + 1.55), (1.3, 1.85, 2.6, 3.1, 3.6, 4.2, 4.75), 0.27)
        if i == 2:
            lot(c, (x + 2.0,), (1.3, 1.85, 2.4, 4.2, 4.75), 0.27)
            lot(c, (x + 2.45, x + 2.9, x + 3.35, x + 3.8), (1.3, 1.8, 4.85), 0.27)
            school(c, x + 3.4, 4.1, 0.75)
    words(c, 6.8, 0.45, "The plant did not move. The dashed line is the same in all three.")
