"""P8, Chapter 9: nobody builds the ball. Left the wrong idea, right the molecules that come and go."""

from _p8_09 import EDGE, FULL, GREY, SEAT, bend_of, cross, cut, figure, hook, page, panel, polar, pool, soap, tint, words


def limb(c, parts):
    """An arm with fingers from thick lines (points, width): first all dark edges, then all light bodies."""
    for grow, ink in ((0.07, GREY), (0.0, tint(GREY, 0.8))):
        for pts, w in parts:
            c.path(pts, color=ink, width=28.35 * (w + grow))
            for p in (pts[0], pts[-1]) if w < 0.6 else (pts[-1],):
                c.circle(p, (w + grow) / 2, color=None, fill=ink)


@figure("p8-09-error-builder", size=(FULL, 2.6), kind="drawing",
        alt="Two panels. On the left, crossed out, a hand holds one molecule and sets it into the gap of a round ball. On the right, with a hook, the "
            "same ball in water without a hand: one molecule comes, another one leaves, and single molecules swim around.")
def builder(c):
    page(c, FULL, 2.6)
    panel(c, 0.15, 0.15, 6.6, 6.45, "somebody sets them")
    panel(c, 6.8, 0.15, 13.3, 6.45)
    words(c, 10.05, 6.13, "they come and go")
    pool(c, 0.35, 0.95, 6.4, 5.7, skin=False, light=0.88)
    pool(c, 7.0, 0.95, 13.1, 5.7, skin=False, light=0.88)
    a = (2.05, 3.0)
    q = cut(c, a, 18, length=1.0, r=0.14, core=0.12, miss=(14,))
    p = polar(a, 90 + 360 * 14 / 18, 2.35)
    soap(c, p, 190, -1, 1.0, 0.14, bend=bend_of(1, 20))
    limb(c, [([(6.35, 3.75), (5.35, 3.65)], 0.85), ([(5.3, 3.9), (4.9, 4.0), (p[0] + 0.2, p[1] + 0.33)], 0.26), ([(5.3, 3.4), (4.95, 3.2), (p[0] + 0.25, p[1] - 0.3)], 0.26)])
    cross(c, 5.95, 5.25, 0.27, width=3.0)
    b = (9.6, 3.2)
    cut(c, b, 18, length=1.0, r=0.14, core=0.12, miss=(3, 14))
    for k, s, ink in ((3, -1, SEAT), (14, 1, EDGE)):
        t = 90 + 360 * k / 18
        u = polar(b, t, 2.05 if s < 0 else 2.25)
        soap(c, u, t + 180, -1, 1.0, 0.14, bend=bend_of(k, 20))
        ends = [polar(b, t - 11 * (1 if k == 14 else -1), 1.75), polar(b, t - 9 * (1 if k == 14 else -1), 2.75)]
        c.path(ends if s > 0 else ends[::-1], arrow="->", width=1.8, color=ink)
    for x, y, t in ((11.3, 5.25, 355), (7.5, 1.45, 10), (11.6, 1.5, 150), (12.75, 2.35, 200)):
        soap(c, (x, y), t, -1, 0.8, 0.14, bend=bend_of(int(t), 60))
    hook(c, 12.75, 5.3, 0.25, width=2.8)
    words(c, 3.35, 0.55, "a plan and a builder: no", colour="mutedtext")
    words(c, 10.05, 0.55, "the ball stays, its members change", colour="mutedtext")
    assert q < 1.6
