"""F2, Chapter 9, fig:tlc-three-lengths. The two ways that make the retention factor, with a ruler."""

from _f2_09 import BLUE, FRONT, HIGH, LOW, YELLOW, page, ruler, span, strip

from chb.figlib import WIDE, figure


@figure("f2-09-three-lengths", size=(WIDE, 2.9), kind="apparatus",
        alt="A strip beside a ruler whose zero is at the start line. A yellow spot has its middle at 13 millimetres, a blue one at 36 millimetres, and the front is at 52 millimetres. "
            "Two arrows go from the start line to the middle of the blue spot and to the front.")
def three_lengths(c):
    page(c, WIDE, 2.9)
    k = 0.085
    p = strip(c, (3.7, 0.25), k, w=26, h=81, start=14, front=FRONT, spots=[(13, LOW, YELLOW, 3.4), (13, HIGH, BLUE, 3.4)])
    ruler(c, p(26, 0)[0] + 0.03, p(0, 0)[1], k, 60)
    span(c, 3.3, p(0, 0)[1], p(0, HIGH)[1])
    span(c, 1.75, p(0, 0)[1], p(0, FRONT)[1])
    c.segment((1.6, p(0, 0)[1]), (3.7, p(0, 0)[1]), color="muted", width=0.6)
    c.segment((3.1, p(0, HIGH)[1]), p(13, HIGH), color="muted", width=0.6)
    c.segment((1.6, p(0, FRONT)[1]), (3.7, p(0, FRONT)[1]), color="muted", width=0.6)
    for x, y, words in ((3.2, 21, ("way of", "the spot")), (1.65, 33, ("way of", "the front"))):
        for i, w in enumerate(words):
            c.text((x, p(0, y)[1] - 0.36 * i), w, pos="left", gap=0, size="footnotesize")
    for y, w in ((0, "start line: 0 mm"), (LOW, "yellow: 13 mm"), (HIGH, "blue: 36 mm"), (FRONT, "front: 52 mm")):
        c.text((p(26, 0)[0] + 0.9, p(0, y)[1]), w, pos="right", gap=0, size="footnotesize")
