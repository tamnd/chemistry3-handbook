"""P6, Chapter 12, fig:ups-three-views. A wobble as a photograph, as particles and as bars."""

from _p6_12 import FILL, FULL, GREY, LOWER, SMALL, STORE, WAY, arrow, grain, graph, page, pi, rect, sin, tint, words

from chb.figlib import figure


@figure("p6-12-three-views-wobble", size=(FULL, 2.7), kind="three-views",
        alt="Three panels. Left: a drop on a glass plate under the lens of a microscope. Middle: a square window with three grains "
        "inside and others outside, some with arrows inwards or outwards. Right: Perrin's bars for 0 to 5 grains, highest at 3.")
def f(c):
    page(c, FULL, 2.7)
    for x, s in ((2.1, "what you see"), (6.7, "what the grains do"), (11.3, "what you count")):
        words(c, x, 6.45, s)
    rect(c, 0.6, 1.5, 3.7, 1.72, color=STORE, fill=STORE, k=0.8)
    c.path([(1.3 + 1.7 * i / 30, 1.72 + 0.42 * sin(pi * i / 30)) for i in range(31)], closed=True, color=WAY, width=1.0, fill=tint(WAY, 0.8))
    c.path([(1.75, 2.45), (2.55, 2.45), (2.75, 3.2), (2.75, 5.3), (1.55, 5.3), (1.55, 3.2)], closed=True, width=1.2, fill=tint(STORE, 0.6))
    words(c, 2.15, 1.05, "drop", size=SMALL)
    words(c, 2.95, 4.2, "lens", pos="right", size=SMALL)
    rect(c, 5.5, 2.2, 7.9, 4.6, width=1.6)
    for x, y in ((6.1, 3.9), (7.2, 3.3), (6.4, 2.7), (4.9, 4.9), (5.0, 2.0), (8.5, 2.6), (8.4, 5.1), (6.6, 5.35), (6.9, 1.6)):
        grain(c, x, y, 0.13)
    arrow(c, (5.05, 4.8), (5.75, 4.35), color=GREY)
    arrow(c, (7.35, 3.25), (8.2, 2.85), color=GREY)
    arrow(c, (6.85, 1.75), (6.75, 2.5), color=GREY)
    words(c, 6.7, 1.05, "3 now, 4 soon", size=SMALL)
    g = graph(c, (10.0, 1.75, 13.0, 5.5), (-0.6, 5.6), (0, 15), range(6), [], "", "")
    for n in range(6):
        v = LOWER.count(n)
        (x0, y0), (x1, y1) = g(n - 0.35, 0), g(n + 0.35, v)
        rect(c, x0, y0, x1, y1, color=WAY, fill=WAY, k=0.6, layer=FILL)
        words(c, (x0 + x1) / 2, y1 + 0.22, f"{v}", size=SMALL)
    words(c, 11.5, 0.95, "grains in the window", size=SMALL)
