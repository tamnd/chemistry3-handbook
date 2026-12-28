"""T4, Chapter 14, fig:rtk-rings-on-a-map. An invented town with the three zones of an invented law. The widths are given and not computed."""

from _t4_14 import FULL, GONE, RIGHT, WRONG, figure, land, lot, page, plant, rings, says, school, words


@figure("t4-14-rings-on-a-map", size=(FULL, 3.4), kind="map",
        alt="A map of an invented town with a plant in the middle of three rings. The inner zone ends at 500 metres and has no homes. The middle zone ends at 1,000 metres and has a few homes and no school. The outer zone ends at 2,000 metres. It has homes, a school and a plan for an alarm. A river runs on the right.")
def views(c):
    page(c, FULL, 3.4)
    land(c, 0.2, 0.3, 9.3, 8.4)
    rings(c, 4.2, 4.35, 1.9)
    plant(c, 4.2, 4.15, 0.7)
    lot(c, (2.68, 3.05), (3.75, 4.75), 0.3)
    lot(c, (1.2, 1.75, 6.55, 7.1), (3.2, 3.8, 4.6, 5.3), 0.3)
    school(c, 5.9, 6.6, 0.9)
    lot(c, (0.8, 1.35, 1.9), (7.55,), 0.3)
    c.segment((7.3, 1.0), (8.25, 1.0), color="ink", width=2.0)
    words(c, 7.75, 0.68, "500 m")
    for i, ((r, name, what), col) in enumerate(zip(((500, "inner zone", ["to 500 m:", "no homes"]), (1000, "middle zone", ["to 1,000 m: few homes,", "no school, no hospital"]), (2000, "outer zone", ["to 2,000 m: homes and", "schools, with a plan"])),
                                                 (WRONG, GONE, RIGHT), strict=True)):
        y = 7.6 - 1.9 * i
        words(c, 9.6, y, name, pos="right", colour=col)
        words(c, 9.6, y - 0.62, what, pos="right")
    says(c, 13.4, 1.0, "invented town,")
    words(c, 13.4, 0.6, "invented law", pos="left", colour="mutedtext", gap=0)
