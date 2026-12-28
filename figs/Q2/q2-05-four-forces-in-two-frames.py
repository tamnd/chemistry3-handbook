"""Q2, Chapter 5, fig:sad-two-frames. The slope at (-1.00, 0.80), split along the axes of the map and along the main directions of the ground."""
from _q2_05 import BAD, FULL, GOOD, HYBRID, STRUT, figure, land, lines, np, num, page, slope, split

AT = np.array([-1.0, 0.8])


@figure("q2-05-four-forces-in-two-frames", size=(FULL, 3.1), kind="graph",
        alt="The same small piece of the map twice, with a black arrow for the slope that points down and a little to the right. Left, it is split into a part of 46 along x and a part of −149 along y. Right, it is split along two slanted lines: 134 along the soft direction, red, and 80 along the stiff one, green.")
def chart(c):
    page(c, FULL, 3.1)
    g = slope(*AT)
    b, soft, stiff = split(*AT)
    soft, stiff = soft * np.sign(soft @ g), stiff * np.sign(stiff @ g)
    assert [round(v, 1) for v in (*g, soft @ g, stiff @ g)] == [46.3, -148.8, 133.8, 79.9] and [round(v, 1) for v in b] == [-274.3, 803.3]
    k = 0.0009
    for x0, frame_, words in ((0.45, ((np.array([1.0, 0]), HYBRID), (np.array([0, 1.0]), HYBRID)), "along the axes of the map"), (7.1, ((soft, BAD), (stiff, GOOD)), "along the soft and the stiff direction")):
        f = land(c, (-1.19, -0.81), (0.63, 0.98), (x0, 0.95, x0 + 6.0, 0.95 + 6.0 * 0.35 / 0.38), levels=tuple(range(-110, 10, 6)), n=80)
        for d, color in frame_:
            c.path([f(*(AT + s * 0.155 * d)) for s in (-1, 1)], color="muted", width=0.8, dash="dashed")
            v = (d @ g) * d
            c.arrow(f(*AT), f(*(AT + k * v)), color=color, width=2.4)
            c.path([f(*(AT + k * v)), f(*(AT + k * g))], color="muted", width=0.7, dash="dotted")
            away = v / np.linalg.norm(v)
            other = np.array([-away[1], away[0]])
            if other @ g > 0:
                other = -other
            c.text(f(*(AT + k * v * 0.62)) + 0.62 * other, STRUT + num(d @ g, 0), gap=0, color=color, halo=True)
        c.arrow(f(*AT), f(*(AT + k * g)), color="ink", width=2.4)
        c.point(f(*AT), color="ink", r=2.6)
        lines(c, x0 + 3.0, 0.45, words)
    lines(c, 6.8, 7.25, "slope at (−1.00, 0.80), the black arrow points uphill")
