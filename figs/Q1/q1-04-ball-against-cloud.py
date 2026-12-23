"""Q1, Chapter 4, fig:vib-ball-against-cloud. The chance of a ball with the energy of the lowest level, and the square of the lowest function."""

from _q1_04 import GREY, INK, MOST, SQUARE, ball, frame, math, np, page, psi, text, tint, under

from chb.figlib import figure

H = 2.6
cloud = lambda q: float(psi(0, q)) ** 2
_q = np.linspace(1, 8, 20001)
OUT = 2 * float(np.sum(psi(0, _q) ** 2) * (_q[1] - _q[0]))
assert round(OUT, 2) == 0.16 and round(2 / math.pi * math.asin(0.5), 3) == 0.333


@figure("q1-04-ball-against-cloud", size=(MOST, H), kind="graph",
        alt="Two curves of the chance against the place in units of b. The curve of the ball is lowest in the middle and shoots up at the turning points, minus 1 and plus 1, where it ends. The purple cloud of the lowest state "
            "is highest in the middle and runs on past both turning points.")
def chances(c):
    page(c, MOST, H)
    f = frame(c, (-3, 3), (0, 1.3), (1.0, 0.95, 11.0, 5.75))
    f.axes("x/b", r"\mathrm{chance}", xticks=(-3, -2, -1, 0, 1, 2, 3), yticks=(), over=(0.15, 0.25))
    under(c, f, cloud, -3, 3)
    f.curve(cloud, -3, 3, color=SQUARE, width=1.9)
    e = math.sqrt(1 - (1 / (1.3 * math.pi)) ** 2)
    pts = [f(q, ball(0, q)) for q in e * np.sin(np.linspace(-math.pi / 2, math.pi / 2, 160))]
    c.path(pts, color=GREY, width=1.7, dash="dashed")
    for s in (-1, 1):
        c.segment(f(s, 0), f(s, 1.3), color=tint(INK, 0.45), width=0.6)
    text(c, *f(1.1, 1.1), "a ball turns back here", INK, "right", gap=0)
    text(c, *f(1.55, 0.35), "cloud of the lowest state", SQUARE, "right", gap=0)
    text(c, *f(-1.1, 0.9), "ball", GREY, "left", gap=0)
