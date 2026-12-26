"""F6, Chapter 11, fig:irb-answer-ammonia. Ammonia in dots, as four pairs at the corners of a tetrahedron, and with one more hydrogen."""

from _f6_11 import FULL, GREY, INK, RED, SOURCE, bold, box, figure, page, say

N, H = "N", "H"


def pair(c, x, y, side, col):
    for e in (-0.12, 0.12):
        c.circle((x + (e if side else 0), y + (0 if side else e)), 0.075, n=24, color=col, fill=col)


@figure("f6-11-answer-ammonia", size=(FULL, 2.1), aspect="auto", kind="three-views",
        alt="Three drawings. Left: N with H to the left, to the right and below, a blue pair of dots on the way to each, and a red pair above. Middle: N in the middle of a tetrahedron, H at three corners, and the red pair at the upper corner. Right: the same dots with a fourth H at the red pair, in brackets with a plus.")
def ammonia(c):
    page(c, FULL, 2.1)
    for x, name in ((2.1, "in signs"), (6.75, "as a particle"), (11.3, "with one more H")):
        say(c, x, 4.95, bold(name), size="small")
    for x, more in ((2.1, 0), (11.3, 1)):
        say(c, x, 2.5, N, size="large")
        for dx, dy in ((-1.0, 0), (1.0, 0), (0, -1.0)) + (((0, 1.0),) if more else ()):
            say(c, x + dx, 2.5 + dy, H, size="large")
            red = dy > 0
            pair(c, x + dx / 2, 2.5 + dy / 2, bool(dy), RED if red else SOURCE)
        if not more:
            pair(c, x, 3.0, True, RED)
    c.path([(9.85, 4.1), (9.7, 4.1), (9.7, 0.95), (9.85, 0.95)], color=INK, width=1.1)
    c.path([(12.75, 4.1), (12.9, 4.1), (12.9, 0.95), (12.75, 0.95)], color=INK, width=1.1)
    say(c, 13.12, 4.1, "+", size="small")
    top, a, b, d, m = (6.75, 4.25), (5.4, 1.5), (7.3, 1.05), (8.15, 1.85), (6.8, 2.35)
    for p, q in ((top, a), (top, b), (top, d), (a, b), (b, d)):
        c.segment(p, q, color="#B8C0CC", width=1.0)
    c.segment(a, d, color="#D9DEE6", width=0.8)
    for p in (a, b, d):
        c.segment(m, p, color=SOURCE, width=1.8)
        c.circle(p, 0.25, n=36, color=GREY, fill="white", width=1.0)
        say(c, p[0], p[1], H)
    c.circle(m, 0.3, n=36, color=GREY, fill="#DCE6FB", width=1.0)
    say(c, m[0], m[1], N)
    pair(c, top[0], top[1], True, RED)
    say(c, 6.75, 0.35, "red: the pair that is left over, and in the new bond both of its electrons come from N", color=GREY)
