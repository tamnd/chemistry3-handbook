"""P5, Chapter 4, fig:shk-two-steps. The way from the lowest rung to the third one, and the two things that open it."""

from _p5_04 import (
    FULL,
    GREY,
    SHAKE,
    TURN,
    Frame,
    Valley,
    across,
    figure,
    math,
    page,
    say,
    says,
    upright,
)

H = 2.7


@figure("p5-04-two-steps-at-once", size=(FULL, H), kind="drawing",
        alt="Left, a ladder in a valley with the rungs 0, 1 and 2 and one long dashed arrow from 0 to 2. Beside it two small graphs. The upper one shows a crooked valley beside a dashed parabola. The lower one shows a bent curve of the dipole beside a dashed straight line. An arrow leads from each one to the ladder.")
def draw(c):
    page(c, FULL, H)
    h = Valley(2990, 260, 0.98, 127.5)
    f = Frame(c, (92, 215), (0, 8400), (0.3, 1.0, 5.6, 5.6))
    f.curve(h, h.walls(7900)[0], h.walls(6700)[1], color="ink", width=1.5)
    level = [h.w * (v + 0.5) - h.x * (v + 0.5) ** 2 for v in range(3)]
    for v, e in enumerate(level):
        a, b = h.walls(e)
        c.segment(f(a, e), f(b, e), width=1.2)
        say(c, *(f(b, e) + (0.15, 0)), f"$v = {v}$" if v == 0 else str(v))
    c.arrow(f(128, level[0]), f(128, level[2]), color=SHAKE, width=2.0, dash="dashed")
    say(c, 3.0, 6.3, "two steps at once", pos="center", size="normalsize", color=SHAKE)
    for y, head, what in ((3.95, "a crooked valley", "energy"), (0.95, "a bent dipole", "dipole")):
        g = Frame(c, (-1.0, 1.6), (0, 1), (8.6, y, 11.6, y + 1.75))
        across(c, g, ())
        upright(c, g, ())
        if what == "energy":
            g.curve(lambda q: 0.62 * q * q, -1.0, 1.25, color=GREY, width=1.1, dash="dashed")
            g.curve(lambda q: 0.62 * ((1 - math.exp(-0.42 * q)) / 0.42) ** 2, -0.88, 1.6, color="ink", width=1.6)
        else:
            c.segment(g(-1, 0.08), g(1.55, 0.95), color=GREY, width=1.1, dash="dashed")
            g.curve(lambda q: 0.421 + 0.341 * q - 0.16 * q * q, -0.62, 1.6, color=TURN, width=1.6)
        say(c, 10.1, y + 2.1, head, pos="center", size="normalsize")
        say(c, 8.45, y + 0.9, what, pos="left", color="mutedtext")
        say(c, 11.75, y + 0.05, "length", color="mutedtext")
        c.arrow((6.8, 2.24) if y < 2 else (7.2, y + 0.6), (5.9, 3.1 if y < 2 else 4.0), color=GREY, width=1.3)
    says(c, 13.3, 0.2, "drawn, dashed is the perfect case")
