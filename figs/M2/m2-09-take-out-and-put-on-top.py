"""A pair of ions leaves the inside of a layer of salt and builds the surface. The moving twin is interactive/take-out-and-put-on-top."""

from _m2_defects import *

S = 0.74
GONE, NEW = ((2, 2), (5, 2)), ((3, 5), (4, 5))             # sodium first, then chloride


@figure("m2-09-take-out-and-put-on-top", size=(FULL, 2.35), aspect="auto", kind="drawing",
        alt="Left: a perfect layer of sodium and chloride ions with an unfinished top row; one sodium ion and one chloride ion inside have a ring. "
            "Right: these two ions lie at the end of the top row, and two dashed rings show their empty places inside.")
def pair(c):
    page(c, FULL, 2.35)
    for x, title, top in ((0.6, "before", 3), (7.8, "after", 5)):
        done = top == 5
        at = layer(c, x, 0.98, 8, 6, S, skip={(i, 5) for i in range(top, 8)}, faults=dict.fromkeys(GONE) if done else {})
        words(c, x + 3.5 * S, 5.55, title, colour="mutedtext")
        for (i, j), r in zip(NEW if done else GONE, (0.42, 0.64)):
            c.circle(at(i, j), r * S, color="ink", width=2.0)
        if done:
            arrow(c, at(2.3, 2.35), at(2.82, 4.42), width=1.8)
            arrow(c, at(4.86, 2.68), at(4.22, 4.3), width=1.8)
    arrow(c, (6.42, 2.8), (7.1, 2.8))
    note(c, 13.45, 0.2, "one layer of an ideal crystal of salt")
