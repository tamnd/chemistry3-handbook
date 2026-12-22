"""P1, Chapter 5, fig:lin-problem-three-drawings. One strip with a red and a blue line, and three drawings of the levels. Only
one of them fits. The levels are made up."""

from _p1_05 import HC, Strip, colour

from chb.figlib import FULL, figure

COLOURS = "real"   # dark mode of the site keeps them
RED, BLUE = 1.9, 2.6                                 # eV, above the lowest level
W = (HC / RED, HC / BLUE)
assert [round(w) for w in W] == [653, 477] and round(HC / (BLUE - RED)) == 1771


@figure("p1-05-problem-three-drawings", size=(FULL, 2.6), kind="drawing",
        alt="A strip with one red line and one blue line. Below, three ladders with three levels each. In a, a short red arrow "
            "and a long blue arrow go up from the lowest level. In b, a long red arrow and a short blue arrow go down to the "
            "lowest level. In c, a short red arrow and a long blue arrow go down to the lowest level.")
def problem_three_drawings(c):
    s = Strip(c, 2.6, 10.6, 4.4, 5.0).ground().lines([(W[0], 1), (W[1], 1)], width=2.2)
    s.scale((400, 500, 600, 700), words=False)
    c.text((10.75, 4.3), "nm", pos="right", gap=2, size="footnotesize")
    k, y0 = 1.1, 0.35
    red, blue = colour(W[0]), colour(W[1])
    for i, name in enumerate("abc"):
        x = 0.6 + 4.6 * i
        c.text((x - 0.15, y0 + k * 2.6), name, pos="left", gap=4)
        for e in (0, RED, BLUE):
            c.segment((x, y0 + k * e), (x + 3.0, y0 + k * e), color="ink", width=1.3)
        for xx, e, col in ((x + 0.9, RED, blue if name == "b" else red), (x + 2.1, BLUE, red if name == "b" else blue)):
            a, b = (xx, y0 + k * e), (xx, y0)
            if name == "a":
                a, b = b, a
            up = 0.05 if b[1] > a[1] else -0.05
            c.arrow(a, (b[0], b[1] - up), color=col, width=2.0)
