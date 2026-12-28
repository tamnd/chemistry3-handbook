"""E3, Chapter 4, fig:egg-check-which-state. Boxes A, B and C with the same four chains. Eight ends in each box."""

from _e3_04 import FULL, GREY, INK, ball, card, chain, figure, page, spline, words

KIND4 = ("plain", "dashed", "beads", "plain")
OPEN = ([(0.4, 5.1), (1.1, 5.5), (1.7, 4.8), (2.4, 5.4), (3.5, 5.0)], [(0.5, 3.7), (1.1, 4.2), (1.8, 3.5), (2.6, 4.2), (3.5, 3.8)],
        [(0.4, 2.3), (1.0, 2.9), (1.7, 2.2), (2.5, 2.9), (3.4, 2.4)], [(0.5, 1.0), (1.2, 1.6), (1.9, 0.8), (2.7, 1.5), (3.5, 1.0)])
NET = ([(0.4, 5.3), (0.9, 4.3), (2.0, 4.0), (2.9, 4.9), (3.5, 5.3)], [(0.45, 2.7), (1.0, 4.2), (1.7, 5.3), (2.8, 4.85), (3.5, 3.6)],
       [(0.4, 1.3), (1.1, 2.1), (2.05, 3.95), (2.6, 2.5), (3.5, 2.6)], [(0.7, 3.2), (1.05, 2.0), (1.8, 0.8), (2.65, 2.35), (3.4, 1.0)])
TIES = ((0.93, 4.23), (2.85, 4.87), (2.0, 3.95), (1.08, 2.05), (2.62, 2.42))


@figure("e3-04-check-which-state", size=(FULL, 2.6), aspect="auto", kind="particles",
        alt="Three boxes, A, B and C, each with four protein chains and eight ends. In A four separate folded balls. In B four "
            "separate open wavy chains. In C the four chains cross each other and are tied together at five places with rings.")
def state(c):
    page(c, FULL, 2.6)
    for k, name in enumerate("ABC"):
        x = 0.15 + 4.6 * k
        card(c, x, 0.2, x + 3.95, 5.95, color=GREY)
        words(c, x + 1.98, 6.3, name)
    for k, (x, y) in enumerate(((1.15, 4.75), (3.05, 4.3), (1.2, 2.2), (3.0, 1.6))):
        ball(c, x, y, 0.7, KIND4[k], 0.9 * k + 0.4, 1.7)
    for k in range(4):
        chain(c, spline([(4.75 + x, y) for x, y in OPEN[k]]), KIND4[k], 1.8)
        chain(c, spline([(9.35 + x, y) for x, y in NET[k]]), KIND4[k], 1.8)
    for x, y in TIES:
        c.circle((9.35 + x, y), 0.2, color=INK, width=1.1)
