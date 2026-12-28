"""T4, Chapter 12, Section 4, for the questions. The four steps as doors. The times are invented."""

from _t4_12 import ENERGY, FULL, MASS, arrow, figure, page, says, tint, words

H = 2.2
DOORS = ((1, "on board", 8.0, 0.22), (2, "one seat further", 0.5, 1.2), (3, "fill up", 0.2, 1.7), (4, "off", 1.0, 0.9))


@figure("t4-12-check-where-is-co", size=(FULL, H), kind="drawing",
        alt="Four walls in a row, each with one door, seen from above. The first door is narrow and has a time of 8 seconds, and many dots wait in front of it. The next three doors are wide, with 0.5, 0.2 and 1 second, and few dots are between them.")
def way(c):
    page(c, FULL, H)
    mid = 2.75
    c.path([(0.2, 1.4), (13.2, 1.4), (13.2, 4.1), (0.2, 4.1)], closed=True, color=None, width=0, fill=tint("#6B7280", 0.93))
    for k, (n, name, seconds, wide) in enumerate(DOORS):
        x = 3.6 + 2.75 * k
        ink = ENERGY if n == 1 else "ink"
        for a, b in ((1.4, mid - wide / 2), (mid + wide / 2, 4.1)):
            c.segment((x, a), (x, b), color=ink, width=4.0)
        words(c, x, 4.45, f"{n}. {name}", colour=ink)
        words(c, x, 1.0, f"{seconds:g} s", colour=ink)
    for i in range(6):
        for j in range(5):
            if abs(j - 2) <= i:
                c.circle((3.1 - 0.5 * i, mid + 0.45 * (j - 2)), 0.14, color=MASS, width=0.9, fill=tint(MASS, 0.4))
    for x, y in ((4.7, 2.75), (7.4, 2.95), (10.6, 2.6), (12.5, 2.8)):
        c.circle((x, y), 0.14, color=MASS, width=0.9, fill=tint(MASS, 0.4))
    arrow(c, [(12.1, 1.75), (13.1, 1.75)])
    says(c, 13.3, 0.35, "invented times")
