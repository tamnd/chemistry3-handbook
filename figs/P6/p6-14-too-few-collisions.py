"""P6, Chapter 14, fig:top-too-few. A dense gas fills the states at the top again, a thin one does not."""

from _p6_14 import ball, ENERGY, FULL, GREY, MARK, page, places, rect, SMALL, words

from chb.figlib import figure


@figure("p6-14-too-few-collisions", size=(FULL, 3.0), kind="particles",
        alt="Two boxes. In the dense one 24 molecules touch often, and 4 of them carry a filled red square. In the thin one there are "
        "6 molecules without a square, and two arrows show that those with a square have left.")
def f(c):
    page(c, FULL, 3.0)
    for x0, n, name, rich in ((0.4, 24, "dense", 4), (7.0, 6, "thin", 0)):
        rect(c, x0, 1.3, x0 + 6.0, 6.6, color="ink", width=1.1)
        for i, (x, y) in enumerate(places(11, n, x0 + 0.35, 1.65, x0 + 5.65, 6.25, 0.62)):
            ball(c, x, y, 0.24, color=GREY, k=0.6)
            if i < rich:
                rect(c, x - 0.09, y - 0.09, x + 0.09, y + 0.09, color=ENERGY, fill=ENERGY, k=0, width=0.6, layer=MARK)
        words(c, x0 + 3.0, 7.0, name)
    for y in (2.8, 5.0):
        ball(c, 12.55, y, 0.24, color=GREY, k=0.6)
        rect(c, 12.46, y - 0.09, 12.64, y + 0.09, color=ENERGY, fill=ENERGY, k=0, width=0.6, layer=MARK)
        c.arrow((12.8, y), (13.35, y), color=ENERGY, width=1.4)
    words(c, 3.4, 0.85, "touches bring new energy in time", size=SMALL)
    words(c, 10.0, 0.85, "those with enough energy have left", size=SMALL)
    words(c, 6.7, 0.3, "filled square: enough energy for the top", size=SMALL, color=ENERGY)
