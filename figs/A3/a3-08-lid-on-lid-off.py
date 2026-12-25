"""A3, Chapter 8, fig:ppr-lid. A closed and an open cup with their strips."""

from _a3_08 import FIRST, SECOND, WATER, cup, model, page, strip, tint, words

from chb.figlib import FULL, figure

H = 3.5


@figure("a3-08-lid-on-lid-off", size=(FULL, H), kind="apparatus",
        alt="Two cups with a strip each. Under a lid of card the air is moist, the front is at 60 mm, and the spots are at 24 and 48 mm. In the open cup small "
            "arrows show water that leaves the strip; the front is at the same height, but the spots stand at 29 and 52 mm.")
def lid(c):
    page(c, FULL, H)
    for x, closed, places, value in ((3.4, True, (24, 48), ("0.40", "0.80")), (10.0, False, (29.4, 51.6), ("0.49", "0.86"))):
        cup(c, x, 0.7, 3.6, 7.0, 0.85, lid=closed)
        c.segment((x - 2.1, 7.82), (x + 2.1, 7.82), color="#A0522D", width=3.0)
        at = strip(c, x, 2.0, 1.4, 0.082, front=60, spots=((places[0], FIRST), (places[1], SECOND)), low=-13, high=71)
        for mm, t, ink in zip(places, value, (FIRST, SECOND), strict=True):
            words(c, x + 0.85, at(mm), t, ink, "right")
        if closed:
            for a, b in ((-1.4, 2.6), (-1.2, 4.2), (-1.45, 5.7), (1.25, 2.6), (1.35, 5.0), (1.2, 6.9), (-1.1, 6.9)):
                c.circle((x + a, b), 0.06, fill=tint(WATER, 0.4), color=WATER, width=0.5)
        else:
            for mm in (12, 24, 36, 48):
                y = at(mm) + 0.05
                c.arrow((x - 0.72, y), (x - 1.35, y + 0.28), color=WATER, width=1.1)
    words(c, 3.4, 0.3, "with a lid: moist air")
    words(c, 10.0, 0.3, "open: water leaves the strip")
    model(c, 13.3, 8.6)
