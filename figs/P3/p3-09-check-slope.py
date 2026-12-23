"""P3, Chapter 9, fig:ice-check-slope. The melting lines of three invented substances and a marked place."""

from _p3_09 import ENTROPY, MATTER, STEAM, draw, graph, page, words

from chb.figlib import WIDE, figure


@figure("p3-09-check-slope", size=(WIDE, 2.7), aspect="auto", kind="graph",
        alt="Pressure against temperature with three melting lines. P leans to the right and is steep. Q leans to the left. R leans to the right and is the flattest. A cross stands to the left of the line of R.")
def slope(c):
    page(c, WIDE, 2.7)
    f = graph(c, (240, 360), (0, 100), (1.2, 1.15, 10.2, 6.15), (240, 260, 280, 300, 320, 340, 360), (0, 50, 100), "temperature in K", "pressure in MPa", left=1.05)
    for name, T, k, col, dash in (("Q", 270, -0.12, STEAM, "dashed"), ("P", 285, 0.10, MATTER, "solid"), ("R", 305, 0.42, ENTROPY, "dash dot")):
        draw(c, f, [(T, 0), (T + 100 * k, 100)], col, 2.4, dash)
        x = f(T + 88 * k, 88)
        words(c, x[0] + (0.4 if k > 0 else -0.4), x[1], name, col)
    x, y = f(318, 60)
    assert 318 < 305 + 0.42 * 60
    for d in (-1, 1):
        c.segment((x - 0.14, y - 0.14 * d), (x + 0.14, y + 0.14 * d), color="ink", width=2.0)
