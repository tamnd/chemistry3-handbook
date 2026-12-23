"""Q1, Chapter 7, fig:gue-summary. The chapter in four pictures: a guess, its energy, a knob, and a table of areas."""

from _q1_07 import BEST, FULL, GAIN, GREY, INK, PLUS, SQUARE, TOTAL, bar, energy, frame, math, motion, np, page, pull, tent, text, tint, walls

from chb.figlib import figure

H = 2.2


@figure("q1-07-summary-guess", size=(FULL, H), kind="story",
        alt="Four pictures: a curve between two walls, a bar that reaches over a line, a valley of the energy with a dot at its lowest place and an arrow toward it, and a table with two rows whose four squares have different shades.")
def summary(c):
    page(c, FULL, H)
    w, y0, y1 = 2.6, 1.2, 4.3
    xs = [0.4 + i * 3.35 for i in range(4)]
    for x, one in zip(xs, ("guess", "it lies over the line", "turn the knob", "or solve the table")):
        text(c, x + w / 2, 0.5, one, INK)
    f = frame(c, (0, 1), (0, 1.15), (xs[0], y0, xs[0] + w, y1))
    c.path([f(x, math.sin(math.pi * x) + 0.2 * math.sin(2 * math.pi * x)) for x in np.linspace(0, 1, 121)], color=PLUS, width=1.8)
    walls(c, xs[0], xs[0] + w, y0, y1 + 0.2)
    g = frame(c, (0, 1), (0, 1.4), (xs[1], y0, xs[1] + w, y1))
    bar(c, g(0.5, 0)[0], y0, g(0, energy(tent))[1], 0.9, SQUARE)
    c.segment(g(0, 0), g(1, 0), color=INK, width=0.6)
    c.segment(g(0, 1), g(1, 1), color=TOTAL, width=1.6)
    text(c, *g(0.88, 1), "$E_1$", INK, "above", gap=3)
    h = frame(c, (0, 1.3), (-0.5, 0.35), (xs[2], y0, xs[2] + w, y1))
    e = lambda u: motion(u) + pull(u)
    c.path([h(u, e(u)) for u in np.linspace(0.02, 1.3, 161)], color=TOTAL, width=1.7)
    c.arrow(h(1.05, e(1.05) + 0.12), h(0.55, e(0.55) + 0.12), color=GAIN, width=1.2)
    c.point(h(BEST, e(BEST)), color=GAIN, r=3.2)
    s = 1.35
    for i in range(2):
        for j in range(2):
            p, q = xs[3] + j * s, y0 + 0.15 + (1 - i) * s
            col = tint(SQUARE, 0.5 if i == j else 0.8)
            c.path([(p, q), (p + s, q), (p + s, q + s), (p, q + s)], closed=True, color=GREY, width=0.8, fill=col, layer=1)
            text(c, p + s / 2, q + s / 2, f"$H_{{{i + 1}{j + 1}}}$", INK)
    for x in xs[:3]:
        c.arrow((x + w + 0.22, 2.75), (x + w + 0.58, 2.75), color=INK, width=0.9)
