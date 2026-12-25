"""M1, Chapter 13, fig:hrd-check-foretell. Four invented plastics on the scale of temperatures."""

from _m1_13 import ROOM, Scale, minus, page, words

from chb.figlib import FULL, figure


FOUR = [("E", (110, 110), None), ("F", (-60, -60), (150, 150)), ("G", (60, 60), (220, 220)), ("H", (-70, -70), (12, 12))]


@figure("m1-13-check-foretell", size=(FULL * 0.95, 2.0), kind="phase-map",
        alt="Four rows on a scale from minus 100 to 250 degrees Celsius. E has only a glass transition at 110. F has its marks at minus 60 and 150. G has 60 and 220. "
            "H has minus 70 and 12. A dashed line stands at 20 degrees.")
def foretell(c):
    page(c, FULL * 0.95, 2.0)
    s = Scale(1.2, 12.5, -100, 250)
    s.axis(c, 1.2, [-100, -50, 0, 50, 100, 150, 200, 250], grid=4.4, name="temperature, °C")
    c.segment((s(20), 1.2), (s(20), 4.45), color=ROOM, width=1.4, dash="dashed")
    words(c, s(20), 4.75, "room", ROOM)
    for k, (name, glass, melt) in enumerate(FOUR):
        y = 4.0 - 0.72 * k
        words(c, 0.5, y, name)
        s.mark(c, y, glass, melt)
