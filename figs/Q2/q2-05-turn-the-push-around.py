"""Q2, Chapter 5, fig:sad-turned. The forces around the high pass, and the same with the part along the soft direction turned around."""
from _q2_05 import BAD, FULL, HIGH, HYBRID, figure, land, lines, math, np, page, slope, split


@figure("q2-05-turn-the-push-around", size=(FULL, 3.0), kind="graph",
        alt="Two copies of the map around the high pass with arrows on a ring of points. Left, blue arrows: they point to the pass along one direction and away from it along the other. Right, red arrows: all of them point towards the pass.")
def chart(c):
    page(c, FULL, 3.0)
    top = np.array(HIGH)
    _, soft, stiff = split(*HIGH)
    for x0, turned, color, words in ((0.45, False, HYBRID, "the forces as they are"), (7.1, True, BAD, "one part turned around")):
        f = land(c, (-1.02, -0.62), (0.44, 0.80), (x0, 0.95, x0 + 6.0, 0.95 + 5.4), levels=tuple(range(-90, 20, 5)), n=80)
        for r, n, shift in ((0.075, 6, 0.3), (0.145, 12, 0.0)):
            for i in range(n):
                a = 2 * math.pi * (i + shift) / n
                p = top + r * np.array([math.cos(a), math.sin(a)])
                force = -slope(*p)
                if turned:
                    force = force - 2 * (force @ soft) * soft
                    assert force @ (top - p) > 0
                v = 0.00042 * force
                n_ = np.linalg.norm(v)
                if n_ > 0.055:
                    v = v * 0.055 / n_
                c.arrow(f(*(p - v / 2)), f(*(p + v / 2)), color=color, width=1.8)
        c.point(f(*HIGH), color="ink", r=3.0)
        lines(c, x0 + 3.0, 0.45, words)
    assert stiff @ soft < 1e-9
    lines(c, 6.8, 6.85, "the high pass in the middle, longer arrows are cut")
