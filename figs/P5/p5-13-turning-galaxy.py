"""P5, Chapter 13, fig:sky-galaxy. A turning ring and its line with two horns. The moving figure turning-galaxy lets the reader choose the
speed and the tilt."""

from _p5_13 import BITE, CO, COOL, FULL, Frame, base, figure, math, page, say, says

H = 2.7
V, TILT, WIDE = 200, 60, 12                                          # km/s, degrees, km/s


@figure("p5-13-turning-galaxy", size=(FULL, H), kind="drawing",
        alt="Left, a ring seen at a slant. Its left half is a solid blue line with an arrow towards us, its right half a dashed red line with an arrow away from us. Right, the line of the whole ring against the shift: a saddle with a high horn at each end, the dashed horn at minus 67 megahertz and the solid one at plus 67.")
def draw(c):
    page(c, FULL, H)
    s = V * math.sin(math.radians(TILT))
    ring = lambda t: (3.0 + 2.2 * math.cos(math.radians(t)), 3.4 + 2.2 * math.cos(math.radians(TILT)) * math.sin(math.radians(t)))  # noqa: E731
    c.path([ring(t) for t in range(90, 271, 3)], color=COOL, width=2.6)
    c.path([ring(t) for t in range(-90, 91, 3)], color=BITE, width=2.6, dash="dashed")
    c.circle((3.0, 3.4), 0.12, color="ink", width=0.8, fill="ink")
    c.arrow((0.8, 3.0), (0.8, 1.9), color=COOL, width=1.4)
    c.arrow((5.2, 3.8), (5.2, 4.9), color=BITE, width=1.4)
    say(c, 0.45, 1.55, "it comes", color=COOL)
    say(c, 5.7, 5.2, "it goes", color=BITE, pos="left")
    say(c, 0.2, 6.2, "a ring, 200 km/s, tilt 60°")
    lim = 110
    f = Frame(c, (-lim, lim), (0, 1.12), (6.9, 0.95, 12.8, 5.3))
    speed = [s * math.cos(math.radians(t + 0.5)) for t in range(360)]
    light = lambda x: sum(math.exp(-0.5 * ((x / 1e3 / CO[1] * 299792.458 - v) / WIDE) ** 2) for v in speed)  # noqa: E731
    xs = [-lim + k for k in range(2 * lim + 1)]
    ys = [light(x) for x in xs]
    top = max(ys)
    horn = xs[ys.index(top)]
    pts = [f(x, w / top) for x, w in zip(xs, ys, strict=True)]
    c.path(pts[:lim + 1], color=BITE, width=1.6, dash="dashed")
    c.path(pts[lim:], color=COOL, width=1.6)
    assert 58 < abs(horn) < 67, horn
    c.segment(f(0, 0), f(0, 1.05), color="muted", width=0.7, dash="dotted")
    base(c, f, "shift, MHz", (-100, -50, 0, 50, 100), over=0.25)
    say(c, 6.9, 6.2, "its line at 115,271 MHz")
    says(c, 5.9, 0.35, "calculated, an invented galaxy")
