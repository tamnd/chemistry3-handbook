"""F2, Chapter 9, fig:tlc-spot-climbs. One strip at four times: the front climbs, and the green spot becomes a blue and a yellow one."""

from _f2_09 import BLUE, FRONT, GREEN, HIGH, LOW, YELLOW, glass, note, page, strip

from chb.figlib import FULL, figure

FRONTS = (None, 14, 30, FRONT)


@figure("f2-09-spot-climbs", size=(FULL, 2.7), kind="apparatus",
        alt="Four glasses with a hanging strip of paper whose end is in water. In the first a green spot sits on a pencil line. In the second the water has passed the spot "
            "and the green is a little higher with a blue upper edge. In the third a blue and a yellow spot are apart. In the fourth the blue one is far above the yellow one, and the water is higher still.")
def spot_climbs(c):
    page(c, FULL, 2.7)
    k = 0.062
    for i, front in enumerate(FRONTS):
        x = 1.35 + 3.0 * i
        glass(c, x, 0.75, 2.3, 5.4, water=0.75)
        f = front or 0
        spots = [(10, 0, GREEN)] if not f else [(10, LOW / FRONT * f, YELLOW), (10, HIGH / FRONT * f, BLUE)]
        p = strip(c, (x - 10 * k, 1.05), k, h=84, front=f if f else -3, spots=spots, mark=True)
        if f and f < 20:
            strip(c, (x - 10 * k, 1.05), k, h=84, front=f, spots=[(10, 3.4, YELLOW, 3.4), (10, 6.6, GREEN, 3.3), (10, 9.4, BLUE, 3.0)])
        c.segment((x - 1.35, 1.05 + 82 * k), (x + 1.35, 1.05 + 82 * k), color="#9A6B3F", width=3.0)
        if i == 3:
            for y, w in ((0, "start line"), (LOW, "yellow"), (HIGH, "blue"), (FRONT, "front")):
                note(c, (x + 1.45, p(0, y)[1]), p(18 if y in (0, FRONT) else 13.5, y), w)
        c.text((x, 0.3), ("the start", "soon after", "later", "at the end")[i], gap=0)
