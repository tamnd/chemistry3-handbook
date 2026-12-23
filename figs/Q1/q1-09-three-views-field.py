"""Q1, Chapter 9, fig:nud-three-views. Bits of paper that move, atoms whose clouds have moved, and a level that has gone down."""

from _q1_09 import FULL, GREY, INK, KINETIC, SQUARE, TOTAL, frame, lean, level, line, math, page, text

from chb.figlib import figure

H = 2.6


@figure("q1-09-three-views-field", size=(FULL, H), kind="three-views",
        alt="Three panels. Left, bits of paper rise from a table toward the round lower side of a balloon with minus signs. Middle, nine atoms: in each the cloud has moved down against the nucleus. "
            "Right, a curve of the energy against the field, a parabola that opens downward, with a level under the dashed old one.")
def views(c):
    page(c, FULL, H)
    xs, w = (0.35, 4.9, 9.45), 3.65
    for x, a, b in zip(xs, ("the table", "the atoms", "the page"), ("bits of paper rise", "each cloud gives way", "the level falls")):
        text(c, x + w / 2, 6.15, a)
        text(c, x + w / 2, 0.4, b)
    m = xs[0] + w / 2
    c.path([(m + 1.5 * math.cos(math.radians(t)), 5.95 + 1.5 * math.sin(math.radians(t))) for t in range(196, 345, 4)], color=KINETIC, width=1.4, smooth=True)
    for t in range(215, 330, 18):
        text(c, m + 1.25 * math.cos(math.radians(t)), 5.95 + 1.25 * math.sin(math.radians(t)), "$-$")
    c.segment((xs[0], 1.25), (xs[0] + w, 1.25), color=INK, width=1.0)
    for x, y, t, up in ((0.45, 1.33, 0, 0), (1.35, 1.5, 70, 0.7), (1.85, 2.3, 30, 0.9), (2.35, 1.7, -60, 0.8), (3.2, 1.33, 0, 0)):
        d = (0.2 * math.cos(math.radians(t)), 0.2 * math.sin(math.radians(t)))
        c.segment((xs[0] + x - d[0], y - d[1]), (xs[0] + x + d[0], y + d[1]), color=INK, width=2.6)
        if up:
            c.arrow((xs[0] + x, y + 0.35), (xs[0] + x, y + 0.35 + up), color=GREY, width=0.9)
    for i in range(3):
        for j in range(3):
            lean(c, xs[1] + 0.6 + 1.22 * i, 1.65 + 1.4 * j, 0.55, 0.12, -90, charge=False, rings=5, dot=0.055)
    f = frame(c, (-1, 1), (-1.15, 0.35), (xs[2] + 0.1, 1.0, xs[2] + w - 0.35, 5.2))
    f.axes(r"\mathcal{E}", "E", xticks=[], yticks=[], over=(0.2, 0.25), xat=-1.15, yat=-1)
    level(c, f(-1, 0)[0], f(1, 0)[0], f(0, 0)[1], GREY, 1.2, "dashed")
    line(c, f, lambda x: -x * x, -1, 1, TOTAL, 1.8)
    c.arrow(f(0.7, 0), f(0.7, -0.47), color=SQUARE, width=1.4)
    text(c, *f(0.0, 0.03), "without a field", GREY, "above", gap=3)
    text(c, *f(0.02, -0.72), "a square", INK)
