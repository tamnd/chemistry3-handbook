"""T4, Chapter 14, fig:rtk-cloud-and-a-town. Seveso 1976: the three zones with the people in them, and the days until somebody told them."""

from _t4_14 import BACK, FULL, GONE, GREEN, GREY, MARK, RIGHT, WRONG, figure, layer, math, page, plant, rect, says, tint, words


@figure("t4-14-cloud-and-a-town", size=(FULL, 3.0), kind="map",
        alt="Left, three zones beside a plant, drawn without a scale. Zone A has 736 residents, zone B 4,737 and zone R 31,800. Right, a line of days: day 0 the cloud, about a week later a public statement, day 15 the first people leave.")
def views(c):
    page(c, FULL, 3.0)
    rect(c, 0.2, 0.9, 7.2, 7.3, colour=GREY, fill=GREEN, k=0.94, layer=BACK)

    def oval(x, y, a, b, colour):
        c.path([(x + a * math.cos(t / 36 * math.pi), y + b * math.sin(t / 36 * math.pi)) for t in range(72)], closed=True, color=colour, width=1.3, fill=tint(colour, 0.82), layer=BACK)

    oval(3.7, 3.85, 3.1, 2.7, RIGHT)
    oval(3.7, 4.2, 2.1, 1.85, GONE)
    oval(3.7, 5.0, 1.2, 0.8, WRONG)
    plant(c, 3.7, 6.05, 0.75)
    words(c, 3.7, 5.0, ["A", "736 people"], colour=WRONG)
    words(c, 3.7, 3.35, ["B", "4,737 people"], colour=GONE)
    words(c, 3.7, 1.75, ["R", "31,800 people"], colour=RIGHT)
    says(c, 7.2, 0.45, "drawn, without a scale")

    def at(d):
        return 6.6 - 5.0 * d / 15

    c.segment((9.0, at(0)), (9.0, at(15)), color="ink", width=1.4)
    for d, name, text, colour in ((0, "day 0, 10 July 1976", ["The cloud leaves the plant."], WRONG), (7, "a week or more", ["A public statement says", "what was in the cloud."], GONE), (15, "day 15", ["The first people", "of zone A leave."], RIGHT)):
        c.circle((9.0, at(d)), 0.13, color=colour, width=1.2, fill=tint(colour, 0.5), layer=MARK)
        words(c, 9.35, at(d) + 0.1, name, pos="right", colour=colour)
        words(c, 9.35, at(d) - 0.35 - 0.2 * (len(text) - 1), text, pos="right")
