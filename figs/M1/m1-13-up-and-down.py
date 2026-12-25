"""M1, Chapter 13, fig:hrd-up-and-down. The simulated length of a band on the way up and on the way back."""

from _m1_13 import BAND, FILL, GREY, ONE, TWO, dot, graph, lines, page, tint, words

from chb.figlib import FULL, figure


@figure("m1-13-up-and-down", size=(FULL, 2.8), kind="graph",
        alt="Length of a rubber band against the mass of paper, simulated. Circles for the growing load go from 81 to 120 millimetres. Squares for the way back lie 1 to 5 millimetres higher and end at 83 millimetres "
            "without paper. The surface between the two lines is tinted.")
def up_down(c):
    page(c, FULL, 2.8)
    f = graph(c, (0, 170), (75, 130), (1.3, 1.3, 13.2, 6.3), [0, 40, 80, 120, 160], [80, 90, 100, 110, 120], "mass of the paper, g", "length of the band, mm", down=0.95)
    up, back = [f(m, u) for m, u, _ in BAND], [f(m, b) for m, _, b in BAND]
    assert all(1 <= b - u <= 5 for _, u, b in BAND)
    c.polygon(up + back[::-1], fill=tint(TWO, 0.8), color=None, layer=FILL)
    c.path(up, color=ONE, width=1.2)
    c.path(back, color=TWO, width=1.2)
    for p, q in zip(up, back, strict=True):
        dot(c, p, "circle", ONE, r=0.11)
        dot(c, q, "square", TWO, r=0.1)
    x, y = f(75, 111)
    words(c, x, y, "back: the load gets smaller", TWO)
    x, y = f(118, 91)
    words(c, x, y, "up: the load grows", ONE)
    words(c, *f(25, 122), "simulated", GREY)
