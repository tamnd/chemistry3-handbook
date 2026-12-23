"""Q1, Chapter 7, fig:gue-overlap. Two equal bells at three distances, their product and its area."""

from _q1_07 import FULL, INK, MINUS, PLUS, SQUARE, frame, math, np, page, text, under

from chb.figlib import figure

H = 2.4
BELL = lambda x: math.pi ** -0.25 * math.exp(-x * x / 2)
S = lambda d: math.exp(-d * d / 4)
FAR = (1.0, 2.5, 4.5)
XS = np.linspace(-9, 9, 6001)
for d in FAR:
    assert abs(sum(BELL(x - d / 2) * BELL(x + d / 2) for x in XS) * (XS[1] - XS[0]) - S(d)) < 1e-6


@figure("q1-07-overlap-as-an-area", size=(FULL, H), kind="graph",
        alt="Three graphs, each with two equal bells, one with a full line and one with a dashed line. As the bells move apart the filled area of their product shrinks: the overlap is 0.78, then 0.21, then 0.01.")
def overlap(c):
    page(c, FULL, H)
    for i, d in enumerate(FAR):
        x0 = 0.35 + i * 4.4
        f = frame(c, (-4.6, 4.6), (0, 0.9), (x0, 1.0, x0 + 3.95, 5.3))
        c.segment(f(-4.6, 0), f(4.6, 0), color=INK, width=0.6)
        under(c, f, lambda x, d=d: BELL(x - d / 2) * BELL(x + d / 2), -4.6, 4.6, SQUARE, 0.45)
        xs = np.linspace(-4.6, 4.6, 201)
        c.path([f(x, BELL(x + d / 2)) for x in xs], color=PLUS, width=1.6)
        c.path([f(x, BELL(x - d / 2)) for x in xs], color=MINUS, width=1.6, dash="dashed")
        text(c, x0 + 1.975, 0.45, f"$S = {S(d):.2f}$", INK)
