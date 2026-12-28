"""T4, Chapter 14, fig:rtk-layers-with-holes. Five layers with holes, and a straight line that finds one hole in each, after the picture of Reason."""

from _t4_14 import BACK, ENERGY, FULL, MARK, arrow, figure, house, layer, page, words

NAMES = (["less in", "store"], ["walls and", "pipes"], ["alarms and", "gauges"], ["people and", "rules"], ["a plan for", "the town"])


@figure("t4-14-layers-with-holes", size=(FULL, 2.9), kind="drawing",
        alt="Five upright slices stand behind each other: less in store, walls and pipes, alarms and gauges, people and rules, a plan for the town. Each slice has some holes. One straight arrow finds a hole in every slice and reaches a house on the right.")
def views(c):
    page(c, FULL, 2.9)
    holes = ((0.5, 0.86), (0.5, 0.17), (0.5, 0.78, 0.2), (0.5, 0.9), (0.5, 0.14, 0.82))
    for i, (h, name) in enumerate(zip(holes, NAMES, strict=True)):
        x = 2.0 + 1.95 * i
        layer(c, x, h, 1.5, 6.2)
        words(c, x + 0.35, 0.75, name)
    y = 1.5 + 0.275 + 0.5 * 4.7
    for i in range(5):
        a = 0.95 if i == 0 else 2.0 + 1.95 * (i - 1) + 0.35
        c.segment((a, y), (2.0 + 1.95 * i, y), color=ENERGY, width=1.8, layer=BACK)
    c.path([(2.0 + 1.95 * 4 + 0.35, y), (12.25, y)], color=ENERGY, width=1.8, arrow="->", layer=MARK)
    house(c, 12.75, y - 0.4, 0.85)
    words(c, 0.75, y + 0.6, "danger", colour=ENERGY)
