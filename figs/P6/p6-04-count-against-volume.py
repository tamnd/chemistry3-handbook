"""P6, Chapter 4, fig:mon-count-volume. Counted points divided by the area and by the volume."""

from _p6_04 import FULL, GREY, MANY, MARK, SMALL, WAY, count_ball, count_plane, graph, log10, page, pi, words

from chb.figlib import figure


@figure("p6-04-count-against-volume", size=(FULL, 2.8), kind="graph",
        alt="Counted points divided by the area or the volume, against the radius from 3 to 200 on a scale of powers. "
            "For the plane the points climb from 0.57 to 0.99. For the ball they climb from 0.50 over 0.78 at the "
            "radius 10 and 0.98 at 100 to 0.99. A dashed line stands at one.")
def f(c):
    page(c, FULL, 2.8)
    where, marks = (1.5, 1.35, 10.6, 5.9), (3, 10, 30, 100, 200)
    f = graph(c, where, (log10(3), log10(230)), (0, 1.1), [log10(v) for v in marks], (0, 0.2, 0.4, 0.6, 0.8, 1.0),
              "radius", "count / area, count / volume", xticklabels=[str(v) for v in marks])
    c.segment(f(log10(3), 1), f(log10(230), 1), color=GREY, width=0.9, dash="dashed")
    radii = (3, 4, 5, 6, 8, 10, 14, 20, 30, 50, 70, 100, 140, 200)
    flat = [count_plane(r) / (pi / 4 * r * r) for r in radii]
    ball = [count_ball(r) / (pi / 6 * r**3) for r in radii]
    assert round(ball[5], 2) == 0.78 and round(1 - ball[-3], 3) == 0.023 and round(1 - ball[-1], 3) == 0.011
    assert round(1 - flat[-3], 3) == 0.013 and (round(flat[0], 2), round(ball[0], 2)) == (0.57, 0.5)
    for row, color, light in ((flat, MANY, True), (ball, WAY, False)):
        pts = [f(log10(r), v) for r, v in zip(radii, row)]
        c.path(pts, color=color, width=0.8)
        for p in pts:
            c.circle(p, 0.08, color=color, width=0.9, fill="white" if light else color, layer=MARK)
    c.circle((11.05, 4.1), 0.08, color=MANY, width=0.9, fill="white")
    words(c, 11.25, 4.1, "part of a circle", pos="right", color=MANY, size=SMALL)
    c.circle((11.05, 3.5), 0.08, color=WAY, width=0.9, fill=WAY)
    words(c, 11.25, 3.5, "part of a ball", pos="right", color=WAY, size=SMALL)
