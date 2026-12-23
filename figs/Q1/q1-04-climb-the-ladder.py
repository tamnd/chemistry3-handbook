"""Q1, Chapter 4, fig:vib-climb-the-ladder. The squares of the functions v = 0, 1, 4 and 12, each with the curve of a ball of the same energy."""

from _q1_04 import FULL, GREY, INK, SQUARE, ball, frame, math, np, page, psi, text, under

from chb.figlib import figure

H = 3.5


@figure("q1-04-climb-the-ladder", size=(FULL, H), kind="graph",
        alt="Four small graphs for the levels 0, 1, 4 and 12. The cloud has one, two, five and thirteen hills. The dashed grey curve of the ball is low in the middle and goes up at the turning points. For level 12 the outer "
            "hills are the highest, and the hills lie around the curve of the ball.")
def climb(c):
    page(c, FULL, H)
    for i, v in enumerate((0, 1, 4, 12)):
        x0, y0 = 0.6 + 6.65 * (i % 2), 4.95 - 4.15 * (i // 2)
        turn = math.sqrt(2 * v + 1)
        edge = turn + 1.9
        top = 1.5 * max(float(psi(v, q)) ** 2 for q in np.linspace(-edge, edge, 2001))
        f = frame(c, (-edge, edge), (0, top), (x0, y0, x0 + 5.7, y0 + 3.2))
        g = lambda q, v=v: float(psi(v, q)) ** 2
        under(c, f, g, -edge, edge, n=500)
        f.curve(g, -edge, edge, color=SQUARE, width=1.4, n=500)
        cut = math.sqrt(turn ** 2 - (1 / (math.pi * top)) ** 2)
        c.path([f(q, ball(v, q)) for q in cut * np.sin(np.linspace(-math.pi / 2, math.pi / 2, 200))], color=GREY, width=1.2, dash="dashed")
        c.segment(f(-edge, 0), f(edge, 0), color=INK, width=0.6)
        for s in (-1, 1):
            c.tick(f(s * turn, 0), (0, 1))
        text(c, *f(0, top), f"$v = {v}$", INK, "above", gap=1)
    text(c, 3.45, 0.4, "marks: turning points of the ball", INK)
    text(c, 10.1, 0.4, "dashed: the ball", GREY)
