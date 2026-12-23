"""Q1, Chapter 5, fig:hat-problem-measured-orbital. Four computed patterns on a screen for hydrogen in a field: the function of the first letter of
the field, exp(-x/2) L(x) with x = xi/n, and a radius on the screen that goes with the square root of xi. They are no pictures of the experiment.
The brightness goes with the size of the function and not with its square, or the outer rings would be too dark to see."""

from _q1_05 import FULL, INK, NIGHT, math, np, page, text

from chb.figlib import FILL, figure

H = 1.75
R, FAR = 1.5, 3.9
LAGUERRE = (lambda x: 1 + 0 * x, lambda x: 1 - x, lambda x: 1 - 2 * x + x * x / 2, lambda x: 1 - 3 * x + 1.5 * x * x - x ** 3 / 6)
_x = np.linspace(0.0003, 16, 16001)
for _k, _f in enumerate(LAGUERRE):                               # k zeros, and the functions are orthonormal
    assert int(np.sum(np.sign(_f(_x[:-1])) * np.sign(_f(_x[1:])) < 0)) == _k
    _big = np.linspace(0, 60, 60001)
    assert abs(float(np.sum(_f(_big) ** 2 * np.exp(-_big))) * 0.001 - 1) < 2e-3


def glow(v):
    """From the night colour over orange to pale yellow."""
    stops = ((0.0, (11, 16, 32)), (0.35, (150, 60, 20)), (0.7, (245, 160, 50)), (1.0, (255, 246, 200)))
    for (a, p), (b, q) in zip(stops, stops[1:]):
        if v <= b:
            t = (v - a) / (b - a)
            return "#" + "".join(f"{round(m + t * (n - m)):02X}" for m, n in zip(p, q))
    return "#FFF6C8"


@figure("q1-05-problem-measured-orbital", size=(FULL, H), kind="orbital",
        alt="Four round patterns on a dark ground, each with a bright spot in the middle. A has two dark circles between bright rings. B has none, it is one spot. C has three dark circles. D has one.")
def screens(c):
    page(c, FULL, H)
    for k, (name, n1) in enumerate((("A", 2), ("B", 0), ("C", 3), ("D", 1))):
        x, y = 1.72 + 3.34 * k, 2.72
        c.path([(x - 1.58, y - 1.58), (x + 1.58, y - 1.58), (x + 1.58, y + 1.58), (x - 1.58, y + 1.58)], closed=True, color=None, fill=NIGHT, layer=FILL)
        last = None
        for j in range(70, 0, -1):
            rho = FAR * (j - 0.5) / 70
            col = glow(min(1.0, abs(float(LAGUERRE[n1](rho * rho))) * math.exp(-rho * rho / 2)) ** 0.8)
            if col != last:
                c.circle((x, y), R * j / 70, n=72, color=None, fill=col, layer=FILL)
            last = col
        text(c, x, 0.65, name, INK, size="normalsize")
