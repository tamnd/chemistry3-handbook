"""Q2, Chapter 5, fig:sad-two-sides. One pass from two sides: the land z = (y^2 - x^2) / 2, once across the road and once along it."""
from _q2_05 import BAD, FULL, GOOD, STRUT, Camera, figure, lines, np, page, patch


def f(x, y):
    return (y * y - x * x) / 2


@figure("q2-05-pass-from-two-sides", size=(FULL, 2.9), kind="drawing",
        alt="The same saddle of land twice. Left, seen from the front: a red road goes up from the left to the pass and down to the right, so the pass is the top. Right, seen from the side: a green line along the ridge comes down to the pass and goes up again, so the pass is the bottom. The other line is seen almost from its end.")
def drawing(c):
    page(c, FULL, 2.9)
    for x0, azimuth, color, up, words, note in ((3.4, -68, BAD, 0, "from the front", ("For the driver on the road", "the pass is the highest place.")),
                                                (10.0, -22, GOOD, 1, "from the side", ("For the walker on the ridge", "the pass is the lowest place."))):
        place = patch(c, Camera(azimuth=azimuth, elevation=34), f, (x0, 4.15), k=2.3, n=16)
        s = np.linspace(-1, 1, 61)
        c.path([place(v, 0, 0.012) for v in s], color=BAD, width=2.8 if up == 0 else 1.8)
        c.path([place(0, v, 0.012) for v in s], color=GOOD, width=2.8 if up else 1.8)
        c.point(place(0, 0, 0.02), color="ink", r=3.4)
        c.text((x0, 7.0), STRUT + words, color="muted")
        lines(c, x0, 0.95, *note, color=color)
    c.segment((6.7, 0.4), (6.7, 7.1), color="light", width=0.6)
