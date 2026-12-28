"""T4, Chapter 3, Section 2. The four pairs of signs and their lines. The still picture of a moving figure."""

from _t4_03 import FULL, GREY, RIGHT, WRONG, figure, page, panel, words

H = 2.35
CASES = (("takes heat, more gas", 1, 1, "goes when hot"), ("gives heat, less gas", -1, -1, "goes when cold"), ("gives heat, more gas", -1, 1, "goes always"), ("takes heat, less gas", 1, -1, "goes never"))


@figure("t4-03-where-it-turns", size=(FULL, H), kind="graph",
        alt="Four small graphs of the Gibbs energy against the temperature. Heat goes in and the entropy rises: the line falls and crosses zero, so the reaction goes when it is hot. Heat comes out and the entropy falls: the line rises and crosses zero, so it goes when it is cold. Heat comes out and the entropy rises: the line is always below zero. Heat goes in and the entropy falls: it is always above zero.")
def way(c):
    page(c, FULL, H)
    for k, (title, h, s, end) in enumerate(CASES):
        x = 0.1 + 3.36 * k
        panel(c, x, 0.1, x + 3.2, 5.85, title)
        zero = 3.0
        c.path([(x + 0.4, 1.2), (x + 0.4, 5.1)], arrow="->", width=0.9)
        c.path([(x + 0.4, zero), (x + 3.0, zero)], arrow="->", width=0.9)
        words(c, x + 0.5, 5.0, "ΔG°", pos="right", colour="mutedtext")
        words(c, x + 2.95, zero - 0.28, "$T$", pos="left", colour="mutedtext")

        def y(u, h=h, s=s):
            return zero + (0.95 if h * s > 0 else 0.45) * h - s * u * 0.72

        n = 40
        for i in range(n):
            a, b = 2.35 * i / n, 2.35 * (i + 1) / n
            c.segment((x + 0.4 + a, y(a)), (x + 0.4 + b, y(b)), color=RIGHT if y((a + b) / 2) < zero else WRONG, width=2.0)
        if h * s > 0:
            c.circle((x + 0.4 + 0.95 / 0.72, zero), 0.09, fill="#ffffff", width=1.3, color=GREY)
            words(c, x + 0.4 + 0.95 / 0.72 + (0.2 if h > 0 else -0.2), zero + 0.35, "$T_1$", pos="right" if h > 0 else "left")
        words(c, x + 1.6, 0.6, end, colour=RIGHT if h * s > 0 or h < 0 else WRONG)
