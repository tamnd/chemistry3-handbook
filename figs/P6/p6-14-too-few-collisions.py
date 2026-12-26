"""P6, Chapter 14, fig:top-too-few. A dense gas fills the states at the top again, a thin one does not."""

from _p6_14 import ball, ENERGY, FULL, GREY, line, MARK, page, places, rect, SMALL, words

from chb.figlib import figure


@figure("p6-14-too-few-collisions", size=(FULL, 3.0), kind="particles",
        alt="Two boxes. In the dense one 22 molecules touch often, and 4 of them carry a filled red square. In the thin one there are "
        "5 molecules without a square. Beside it stand two with a square that have gone over the line.")
def f(c):
    page(c, FULL, 3.0)
    for x0, wide, n, name, rich in ((0.3, 5.3, 22, "dense", 4), (6.0, 5.0, 5, "thin", 0)):
        rect(c, x0, 1.7, x0 + wide, 6.6, color="ink", width=1.1)
        for i, (x, y) in enumerate(places(11, n, x0 + 0.35, 2.05, x0 + wide - 0.35, 6.25, 0.62)):
            ball(c, x, y, 0.24, color=GREY, k=0.6)
            if i < rich:
                rect(c, x - 0.09, y - 0.09, x + 0.09, y + 0.09, color=ENERGY, fill=ENERGY, k=0, width=0.6, layer=MARK)
        words(c, x0 + wide / 2, 7.0, name)
    line(c, (11.6, 1.7), (11.6, 6.6))
    for y in (3.2, 4.9):
        ball(c, 12.15, y, 0.24, color=GREY, k=0.6)
        rect(c, 12.06, y - 0.09, 12.24, y + 0.09, color=ENERGY, fill=ENERGY, k=0, width=0.6, layer=MARK)
        c.arrow((12.45, y), (13.05, y), color=ENERGY, width=1.4)
    words(c, 12.35, 7.0, "over the line", size=SMALL, color=ENERGY)
    words(c, 2.95, 1.2, "touches bring new energy in time", size=SMALL)
    words(c, 9.5, 1.2, "those with enough energy have left", size=SMALL)
    words(c, 6.7, 0.45, "filled square: enough energy for the top", size=SMALL, color=ENERGY)
