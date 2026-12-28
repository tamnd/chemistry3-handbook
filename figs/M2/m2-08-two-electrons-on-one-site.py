"""M2, Chapter 8, fig:mse-price. A row of ions with one movable electron on each; one hop puts two on one ion and costs U."""

from _m2_08 import ANTI, ATOM, ELECTRON, FILL, FULL, HOLE, MARK, dot, figure, page, say


@figure("m2-08-two-electrons-on-one-site", size=(FULL, 2.4), kind="particles",
        alt="Two rows of five circles. In the upper row each circle holds one blue electron. In the lower row the second circle holds an empty ring, the third one holds two electrons, "
            "and an arrow leads from the one to the other. The third circle is marked with the price U.")
def price(c):
    page(c, FULL, 2.4)
    xs = [4.2 + 1.7 * i for i in range(5)]
    for y, words in ((4.7, "before"), (1.9, "after")):
        say(c, 0.5, y, words, pos="right")
        for i, x in enumerate(xs):
            two = y < 3 and i == 2
            c.circle((x, y), 0.62, color=ANTI if two else ATOM, width=1.6 if two else 0.8, fill="#F3F4F6", layer=FILL)
            if two:
                dot(c, x - 0.24, y, ELECTRON, r=0.14)
                dot(c, x + 0.24, y, ELECTRON, r=0.14)
            elif y < 3 and i == 1:
                c.circle((x, y), 0.14, color=HOLE, width=1.3, fill="white", layer=MARK)
            else:
                dot(c, x, y, ELECTRON, r=0.14)
    c.curve([(xs[1], 2.65), (xs[1] + 0.3, 3.25), (xs[2] - 0.3, 3.25), (xs[2], 2.68)], color=ELECTRON, width=1.4, arrow="->")
    say(c, xs[2], 0.85, "costs $U$", color=ANTI)
