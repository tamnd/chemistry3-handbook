"""O2, Chapter 5, fig:acy-push. The share of ester for a chosen amount of alcohol and a chosen constant, the still picture of interactive/push-the-ester."""

import math

from _o2_05 import MARK, np, page, words

from chb.figlib import FULL, figure

H = 2.9
N, K = 3.0, 4.0
PARTS = (("acid", "#1D4ED8"), ("alcohol", "#6B7280"), ("ester", "#0F6868"), ("water", "#B45309"))


def ester(n, k):
    """The share x with x * x = k * (1 - x) * (n - x), in a form that also holds for k = 1."""
    b = k * (1 + n)
    return 2 * k * n / (b + math.sqrt(b * b - 4 * (k - 1) * k * n))


@figure("o2-05-push-the-ester", size=(FULL, H), aspect="auto", kind="graph",
        alt="Left, a curve: the share of ester against the parts of alcohol from 0 to 20 for a constant of 4, with a dot at 3 parts and 0.90. Right, four blocks for this dot: "
            "acid 0.10, alcohol 2.10, ester 0.90 and water 0.90.")
def push(c):
    page(c, FULL, H)
    x0, x1, y0, y1 = 1.3, 7.3, 1.3, 6.2

    def at(n, v):
        return x0 + (x1 - x0) * n / 20, y0 + (y1 - y0) * v
    for v in (0, 0.5, 1):
        c.segment(at(0, v), at(20, v), color="light", width=0.5)
        words(c, x0 - 0.15, at(0, v)[1], f"{v:g}", pos="left")
    for n in (0, 5, 10, 15, 20):
        c.segment((at(n, 0)[0], y0), (at(n, 0)[0], y0 - 0.1), width=0.6)
        words(c, at(n, 0)[0], y0 - 0.36, str(n))
    c.path([(x0, y0), (x1 + 0.3, y0)], width=0.6, arrow="->")
    c.path([(x0, y0), (x0, y1 + 0.4)], width=0.6, arrow="->")
    words(c, x0 + 0.15, y1 + 0.38, "share of ester", pos="right")
    words(c, x1, 0.4, "parts of alcohol for one part of acid", pos="left")
    c.curve([at(n, ester(n, K)) for n in np.linspace(0, 20, 401)], color="#0F6868", width=1.6)
    x = ester(N, K)
    assert abs(x * x / ((1 - x) * (N - x)) - K) < 1e-9
    c.segment(at(N, 0), at(N, x), color="muted", width=0.8, dash="dashed")
    c.circle(at(N, x), 0.13, n=40, fill="#0F6868", color="white", width=0.8, layer=MARK)
    words(c, *at(N + 0.8, x - 0.12), f"{x:.2f}", "#0F6868", "right")
    words(c, *at(10, 0.42), "$K = 4.0$")
    words(c, *at(10, 0.27), "alcohol: 3.0 parts")
    b0, unit = 1.3, 2.1
    words(c, 10.9, 6.58, "in the mixture at the end")
    for k, ((name, ink), v) in enumerate(zip(PARTS, (1 - x, N - x, x, x), strict=True)):
        a = 8.75 + 1.17 * k
        c.polygon([(a, b0), (a + 0.8, b0), (a + 0.8, b0 + unit * v), (a, b0 + unit * v)], fill=ink, color=None)
        words(c, a + 0.4, b0 + unit * v + 0.3, f"{v:.2f}")
        words(c, a + 0.4, b0 - 0.36, name, ink)
    c.segment((8.5, b0), (13.3, b0), width=0.8)
