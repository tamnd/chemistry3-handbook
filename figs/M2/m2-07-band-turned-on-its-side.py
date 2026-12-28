"""M2, Chapter 7, fig:rtb-turned. Forty waves with equal steps in k, their heights, and how many of them fall into each step of energy."""

from _m2_bands import (
    BACK,
    BAND,
    FULL,
    FULLC,
    MARK,
    band,
    figure,
    k_frame,
    math,
    np,
    page,
    say,
    tint,
)

N = 40
T = [(j + 0.5) * math.pi / N for j in range(N)]
STEPS = np.linspace(-2, 2, 9)
COUNT = np.histogram([band(t) for t in T], STEPS)[0]
assert list(COUNT) == [9, 4, 4, 3, 3, 4, 4, 9] and sum(COUNT) == N


@figure("m2-07-band-turned-on-its-side", size=(FULL, 3.0), kind="graph",
        alt="Three drawings side by side with the same axis of energy. Left, forty dots on the curve of a band, with equal steps in k. Middle, the heights of the dots as short "
            "lines, which crowd at the bottom and at the top. Right, bars that count the lines in eight equal steps of energy: 9, 4, 4, 3, 3, 4, 4, 9.")
def turned(c):
    page(c, FULL, 3.0)
    f = k_frame(c, (0.9, 1.2, 5.3, 6.5), up=(-2.15, 2.15))
    for t in T:
        p = f(t, band(t))
        c.circle(p, 0.07, color=None, fill=BAND, layer=MARK)
        c.segment(p, (6.4, p[1]), color="light", width=0.5, layer=BACK)
        c.segment((6.4, p[1]), (7.7, p[1]), color=FULLC, width=1.0)
    for a, b, n in zip(STEPS, STEPS[1:], COUNT, strict=False):
        y0, y1 = f(0, a)[1], f(0, b)[1]
        c.segment((6.3, y0), (12.9, y0), color="muted", width=0.6, dash="dotted", layer=BACK)
        c.polygon([(8.9, y0 + 0.04), (8.9 + 0.38 * n, y0 + 0.04), (8.9 + 0.38 * n, y1 - 0.04), (8.9, y1 - 0.04)], color=BAND, width=0.8, fill=tint(BAND, 0.7))
        c.text((8.9 + 0.38 * n, (y0 + y1) / 2), str(n), pos="right", gap=4)
    c.segment((6.3, f(0, 2)[1]), (12.9, f(0, 2)[1]), color="muted", width=0.6, dash="dotted", layer=BACK)
    c.path([(8.9, 1.2), (8.9, 6.7)], color="ink", width=0.9, arrow="->")
    c.label((0.85, 6.7), "E", pos="left", gap=3)
    say(c, 3.1, 0.25, "equal steps in $k$")
    say(c, 7.05, 0.65, "the levels")
    say(c, 10.7, 0.65, "levels in each step")
