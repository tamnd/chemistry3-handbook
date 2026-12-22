"""F2, Chapter 1, fig:rsk-blame. Two readings of one report: the search for a person, and the question why it looked right."""

from _f2_01 import CALM, CLOTH, HOT, bubble, person, slice_, words

from chb.figlib import FULL, figure


@figure("f2-01-blame-or-question", size=(FULL, 2.35), panels=2, kind="drawing",
        alt="Two people with a report in the hand. A: she asks, who was it? Behind her stand six slices, and each has its hole as before. B: he asks, why did it look right? Behind "
            "him stand the six slices, and four of the holes are closed with a patch.")
def blame(a, b):
    for c, cap, say, colour, cloth, patched in ((a, "The search ends.", "Who was it?", HOT, CLOTH[2], 0), (b, "The search begins.", ["Why did it", "look right?"], CALM, CLOTH[3], 4)):
        c.view(-0.1, 6.5, -0.1, 5.05)
        c.caption = cap
        c.segment((0, 0), (6.4, 0), width=0.9)
        person(c, 1.0, 0, 3.1, cloth=cloth, arms=[[(0.12, 0.7), (0.2, 0.56), (0.31, 0.62)], [(-0.12, 0.7), (-0.18, 0.55), (-0.15, 0.42)]])
        c.polygon([(1.85, 1.75), (2.35, 1.85), (2.2, 2.6), (1.7, 2.5)], fill="white", width=0.9)
        for k in (0.25, 0.42, 0.59):
            c.segment((1.85 - 0.15 * k + 0.08, 1.75 + 0.75 * k), (2.3 - 0.15 * k - 0.05, 1.84 + 0.75 * k), width=0.6)
        bubble(c, 2.05, 4.3, 3.1, 1.1, say, (1.35, 3.12), size="small", colour=colour)
        for i in range(6):
            hole = [(0.5, 0.5, 0.22)]
            slice_(c, 3.15 + 0.6 * i, 0.72, h=2.1, w=0.24, lean=0.25, holes=[] if i in (0, 1, 2, 4) and patched else hole, patch=hole if i in (0, 1, 2, 4) and patched else [])
        words(c, 4.9, 3.42, "six holes" if not patched else "two holes, four patches", color=colour)
