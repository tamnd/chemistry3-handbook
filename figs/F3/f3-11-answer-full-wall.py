"""F3, Chapter 11, fig:man-answer-full-wall. A wall with room for five units holds back the same number from a large and from a small sample."""

from _f3_11 import IN, OUT, tint

from chb.figlib import WIDE, figure

WALL = [(0.09, 0.25), (0.09, 0.6), (0.09, 0.95), (1.51, 0.4), (1.51, 0.8)]


@figure("f3-11-answer-full-wall", size=(WIDE, 2.0), panels=2, cols=2, kind="particles",
        alt="Two beakers with solution. In both, five red-brown dots sit on the wall. In the first eleven grey-blue dots swim in the solution, in the "
            "second three.")
def answer_full_wall(a, b):
    many = [(0.4, 0.2), (0.75, 0.32), (1.15, 0.18), (0.35, 0.55), (0.62, 0.72), (0.95, 0.6), (1.25, 0.5), (0.4, 1.0), (0.8, 1.05), (1.15, 0.95), (0.98, 0.3)]
    few = [(0.5, 0.35), (1.1, 0.55), (0.65, 0.95)]
    assert (len(many) + 5, len(few) + 5) == (16, 8)
    for c, free, name in ((a, many, "16 in, 11 seen"), (b, few, "8 in, 3 seen")):
        c.polygon([(0, 0), (1.6, 0), (1.6, 1.2), (0, 1.2)], fill=tint(IN, 0.88), color=tint(IN, 0.88), width=0.2)
        c.path([(0, 1.5), (0, 0), (1.6, 0), (1.6, 1.5)], width=1.4)
        for p in free:
            c.point(p, color=IN, r=3.4)
        for p in WALL:
            c.point(p, color=OUT, r=3.4)
        c.caption = name
