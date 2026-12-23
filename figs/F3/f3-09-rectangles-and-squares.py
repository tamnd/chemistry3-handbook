"""F3, Chapter 9, fig:fit-rectangles-and-squares. The slope of the hand fit as one area over another."""

from _f3_09 import HAND, HAND_X, HAND_Y, LINE, READ, frame, near, tint

from chb.figlib import FULL, figure

K = 0.025                 # cm for one unit, the same in both directions, so that a square is a square

PAIRS = [(x - HAND.xm, y - HAND.ym) for x, y in zip(HAND_X, HAND_Y, strict=True)]
AREAS = [round(p * q) for p, q in PAIRS]
SQUARES = [round(p * p) for p, _ in PAIRS]
assert AREAS == [3944, 1905, 46, 687, 7655] and SQUARES == [2480, 1282, 77, 369, 5655]
assert near(sum(p * q for p, q in PAIRS), 14237.2, 6) and near(sum(p * p for p, _ in PAIRS), 9862.8, 6)


@figure("f3-09-rectangles-and-squares", size=(FULL, 2.7), panels=2, cols=2, kind="drawing",
        alt="Two pictures with their middle at the mean of the five points. Left, a rectangle reaches from the middle to each "
            "point; the largest, for the last point, is 75 wide and 102 high. All five rectangles lie to the upper right "
            "or to the lower left. Right, the same widths carry squares. The rectangles are together 1.44 times as large.")
def rectangles_and_squares(left, right):
    box = (0, 0, 150 * K, 205 * K)
    f = frame(left, (-60, 90), (-90, 115), box, x="X", y=r"y-\bar{y}", xticks=(-40, 0, 40, 80), yticks=(-80, -40, 0, 40, 80),
              grid=False)
    g = frame(right, (-60, 90), (-90, 115), box, x="X", y="X", xticks=(-40, 0, 40, 80), yticks=(-80, -40, 0, 40, 80),
              grid=False)
    for h in (f, g):
        h.c.segment(h(-60, 0), h(90, 0), color="muted", width=0.6)
        h.c.segment(h(0, -90), h(0, 115), color="muted", width=0.6)
    for p, q in sorted(PAIRS, key=lambda t: -abs(t[0])):
        left.polygon([f(0, 0), f(p, 0), f(p, q), f(0, q)], fill=tint(LINE, 0.72), color=LINE, width=0.7)
        right.polygon([g(0, 0), g(p, 0), g(p, p), g(0, p)], fill=tint(READ, 0.72), color=READ, width=0.7)
        f.point(p, q, color=READ, r=2.2)
    left.text(f(37, 70), "sum 14,237", pos="center", color=LINE, gap=0)
    right.text(g(37, 48), "sum 9863", pos="center", color=READ, gap=0)
    left.caption = "width times height"
    right.caption = "width times width"
