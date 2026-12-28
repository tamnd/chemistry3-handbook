"""Q2, Chapter 5, fig:sad-trust. The ground along the soft direction of the high pass, and the parabola with the same curvature."""
from _q2_05 import BACK, BAD, FULL, HIGH, STRUT, figure, frame, height, lines, np, num, page, split, tint


@figure("q2-05-radius-of-trust", size=(FULL, 2.6), kind="graph",
        alt="The height against the distance from the high pass along the soft direction. The ground, a black line, falls to both sides, steeply to one and gently to the other. The parabola, dashed red, falls the same on both sides. Inside a grey band from −0.1 to 0.1 the two lines are close, and outside they part.")
def chart(c):
    page(c, FULL, 2.6)
    b, soft, _ = split(*HIGH)
    soft = soft if soft[0] < 0 else -soft

    def ground(s):
        return height(*(np.array(HIGH) + s * soft)) - height(*HIGH)

    got = [(num(b[0] * s * s / 2, 1), num(ground(s), 1), num(ground(-s), 1)) for s in (0.1, 0.2, 0.3)]
    assert got == [("−3.8", "−4.2", "−2.9"), ("−15.0", "−15.9", "−8.0"), ("−33.8", "−27.7", "−10.6")], got
    f = frame(c, (-0.4, 0.4), (-40, 4), (1.6, 1.1, 11.6, 6.0))
    f.axes("", "", xticks=(-0.4, -0.3, -0.2, -0.1, 0, 0.1, 0.2, 0.3, 0.4), yticks=(-40, -30, -20, -10, 0), grid=True, over=0)
    lo, hi = f(-0.1, -40), f(0.1, 4)
    c.polygon([lo, (hi[0], lo[1]), hi, (lo[0], hi[1])], color=None, fill=tint("#64748B", 0.78), layer=BACK)
    s = np.linspace(-0.4, 0.4, 161)
    c.path(f.pts(s, np.array([ground(t) for t in s])), color="ink", width=2.4)
    t = s[np.abs(s) <= 0.3262]
    c.path(f.pts(t, b[0] * t * t / 2), color=BAD, width=2.0, dash="dashed")
    for d in (-0.3, 0.3):
        c.point(f(d, ground(d)), color="ink", r=2.4)
        c.point(f(d, b[0] * d * d / 2), color=BAD, r=2.4)
    c.text(f(-0.22, -4.2), STRUT + "ground", gap=0, halo=True)
    c.text(f(-0.255, -27), STRUT + "parabola", pos="right", gap=0, color=BAD, halo=True)
    lines(c, f(0, 0)[0], 6.35, "radius 0.1", color="muted")
    lines(c, 6.6, 0.35, "distance from the high pass along the soft direction")
    lines(c, 1.6, 6.35, "height above the pass", pos="right")
    lines(c, 11.85, 2.6, "to the", "left valley", pos="right", color="muted")
    lines(c, 1.75, f(0, -14.5)[1], "to the", "middle valley", pos="right", color="muted")
