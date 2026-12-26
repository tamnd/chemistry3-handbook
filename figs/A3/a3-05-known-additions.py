"""A3, Chapter 5, fig:glw-additions. Known additions to a diluted drink, with simulated scatter; the crossing is far outside of the points."""

import random

from _a3_05 import BACK, DISTURB, FULL, GLOW, ball, graph, page, rect, sqrt, tint, words

from chb.figlib import figure


@figure("a3-05-known-additions", size=(FULL, 3.2), kind="graph",
        alt="A graph of the glow against the added quinine from minus 4 to 4 milligrams in a litre. Five blue points at 0, 1, "
            "2, 3 and 4 scatter around a line. The line is drawn backwards and meets the axis at minus 2.3. An orange field "
            "on the axis reaches from minus 3.3 to minus 1.2. A pale band around the line is wide there.")
def fig(c):
    page(c, FULL, 3.2)
    r = random.Random(4)
    xs = [0, 1, 2, 3, 4]
    e = [r.gauss(0, 1) for _ in xs]
    m, k = sum(e) / 5, sum((x - 2) * v for x, v in zip(xs, e, strict=True)) / 10
    e = [v - m - k * (x - 2) for x, v in zip(xs, e, strict=True)]
    s = sqrt(sum(v * v for v in e) / 3)
    end, wide = -57 / 25, 26 / 25
    want = wide / sqrt(1 / 5 + (2 - end) ** 2 / 10)
    ys = [x - end + v * want / s for x, v in zip(xs, e, strict=True)]
    b1 = sum((x - 2) * y for x, y in zip(xs, ys, strict=True)) / 10
    b0 = sum(ys) / 5 - 2 * b1
    rest = sqrt(sum((y - b0 - b1 * x) ** 2 for x, y in zip(xs, ys, strict=True)) / 3)
    assert abs(-b0 / b1 - end) < 1e-9 and abs(rest / b1 * sqrt(1 / 5 + (sum(ys) / 5) ** 2 / (b1 ** 2 * 10)) - wide) < 1e-9
    f = graph(c, (0.9, 1.45, 10.0, 7.0), (-4, 4.4), (0, 8.5), (-4, -3, -2, -1, 0, 1, 2, 3, 4), (), "added quinine in the cell / (mg/L)", "glow", grid=False)
    half = lambda x: want * sqrt(1 / 5 + (x - 2) ** 2 / 10)
    xx = [-4 + 0.1 * i for i in range(85)]
    up = [f(x, min(8.5, max(0, x - end + half(x)))) for x in xx]
    low = [f(x, min(8.5, max(0, x - end - half(x)))) for x in xx]
    c.path(up + low[::-1], closed=True, color=None, fill=tint(GLOW, 0.88), layer=BACK)
    f.curve(lambda x: b0 + b1 * x, 0, 4.4, color=GLOW, width=1.8)
    f.curve(lambda x: b0 + b1 * x, end, 0, color=GLOW, width=1.4, dash="dashed")
    c.segment(f(0, 0), f(0, 8.5), color="ink", width=1.0)
    p, q = f(end - wide, 0), f(end + wide, 0)
    rect(c, p[0], p[1], q[0], p[1] + 0.4, color=DISTURB, fill=DISTURB, k=0.75, width=1.0, layer=BACK)
    for x, y in zip(xs, ys, strict=True):
        ball(c, *f(x, y), 0.12)
    words(c, f(end, 0)[0] - 0.4, 3.6, "2.3 ± 1.0 mg/L", color=DISTURB)
    c.arrow((f(end, 0)[0], 3.3), (f(end, 0)[0], 2.0), color=DISTURB, width=1.0)
    words(c, 10.2, 3.9, "times 25:", "57 ± 26 mg/L", "in the drink", pos="right", color=DISTURB)
    words(c, 10.2, 6.3, "a model with", "simulated scatter", pos="right", color="mutedtext")
