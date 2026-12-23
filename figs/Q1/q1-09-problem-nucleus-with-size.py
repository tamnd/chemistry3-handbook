"""Q1, Chapter 9, fig:nud-problem-nucleus. The potential energy of an electron near a point and near a ball, in units of 1/R."""

from _q1_09 import GREY, INK, KINETIC, MOST, TOTAL, frame, line, page, text

from chb.figlib import figure

H = 2.8
ball = lambda x: -(3 - x * x) / 2 if x < 1 else -1 / x
N = 100000
MEAN = sum(3 * x * x * (ball(x) + 1 / x) / N for x in ((k + 0.5) / N for k in range(N)))
assert round(MEAN, 6) == 0.3


@figure("q1-09-problem-nucleus-with-size", size=(MOST, H), kind="graph",
        alt="A graph of the potential energy against the distance in radii of the ball. Outside the ball one curve holds for both. Inside, from the distance 1 to 0, the curve of the ball levels off at -1.5, and the curve of the point falls without end. The area between them is filled.")
def nucleus(c):
    page(c, MOST, H)
    f = frame(c, (0, 4), (-4, 0), (2.0, 0.6, 10.2, 5.7))
    f.axes("r/R", r"V\,R", xticks=[1, 2, 3, 4], yticks=[-4, -3, -2, -1, 0], xat=0, xticklabels=["", "", "", ""], over=0.2)
    for k in range(1, 5):
        text(c, *f(k, 0), str(k), INK, "above", gap=4)
    xs = [0.25 + 0.75 * k / 60 for k in range(61)]
    c.path([f(x, -1 / x) for x in xs] + [f(x, ball(x)) for x in reversed(xs)] + [f(0, -1.5), f(0, -4)], closed=True, color=None, fill="#F3D3DA")
    c.segment(f(1, 0), f(1, -4), color=GREY, width=0.9, dash="dashed")
    line(c, f, lambda x: -1 / x, 0.25, 1, KINETIC, 1.8, "dashed")
    line(c, f, ball, 0, 4, TOTAL, 2.0)
    text(c, *f(0.3, -3.6), "point", KINETIC, "right", gap=8)
    text(c, *f(0.12, -1.42), "ball", TOTAL, "above right", gap=1)
    text(c, *f(1.05, -2.6), "outside: the same", INK, "right", gap=3)
