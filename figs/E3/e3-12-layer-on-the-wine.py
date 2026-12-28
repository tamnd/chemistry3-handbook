"""E3, Chapter 12, fig:mbc-layer. A layer of bacteria between the air and the liquid."""

from _e3_12 import (
    ACID,
    ALCOHOL,
    BACK,
    CELL,
    FILL,
    FULL,
    GREY,
    INK,
    arrow,
    ball,
    figure,
    page,
    rod,
    smooth,
    tint,
    words,
)


@figure("e3-12-layer-on-the-wine", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="A vessel cut open. Above is air with pairs of red balls, oxygen. On the liquid lies a layer of rods held by threads. "
            "In the liquid below, teal balls of alcohol go up to the layer, and violet balls of acetic acid sink down.")
def layer_on_the_wine(c):
    page(c, FULL, 2.9)
    x0, x1, top = 0.4, 9.0, 4.45
    c.polygon([(x0, 0.4), (x1, 0.4), (x1, top), (x0, top)], fill=tint("#BE123C", 0.86), color=None, layer=BACK)
    c.path([(x0, 7.0), (x0, 0.4), (x1, 0.4), (x1, 7.0)], color=INK, width=1.6)
    c.polygon([(x0, top - 0.3), (x1, top - 0.3), (x1, top + 0.3), (x0, top + 0.3)], fill=tint(CELL, 0.82), color=None, layer=FILL)
    for k in range(11):
        rod(c, x0 + 0.45 + 0.77 * k, top + 0.1 * (-1) ** k, 0.55, 0.2, 25 * (-1) ** k)
    for k in range(8):
        c.path(smooth([(x0 + 0.1 + 1.05 * k, top - 0.2), (x0 + 0.5 + 1.05 * k, top + 0.22), (x0 + 0.95 + 1.05 * k, top - 0.15)]), color=GREY, width=0.7)
    OX = "#B91C1C"
    for x, y in ((1.2, 6.4), (2.8, 5.75), (4.5, 6.5), (6.2, 5.8), (7.9, 6.45)):
        ball(c, x - 0.13, y, OX, 0.14)
        ball(c, x + 0.13, y, OX, 0.14)
    for x, y in ((1.2, 6.1), (4.5, 6.2), (7.9, 6.15)):
        arrow(c, (x, y), (x, 4.95), OX, 1.4)
    for x, y in ((1.0, 2.6), (3.4, 2.4), (5.8, 2.7), (8.0, 2.3), (2.2, 1.1), (6.8, 1.2)):
        ball(c, x, y, ALCOHOL, 0.15)
    for x, y in ((1.0, 2.85), (3.4, 2.65), (5.8, 2.95)):
        arrow(c, (x, y), (x, 3.95), ALCOHOL, 1.4)
    for x, y in ((2.2, 2.3), (4.6, 1.9), (7.0, 2.4), (4.0, 0.9), (8.2, 1.0)):
        ball(c, x, y, ACID, 0.15)
    for x, y in ((2.2, 2.6), (4.6, 2.2), (7.0, 2.7)):
        arrow(c, (x, 3.95), (x, y), ACID, 1.4)
    words(c, 9.35, 6.2, "oxygen from the air", "right", OX)
    words(c, 9.35, 4.65, "a layer of bacteria", "right", CELL)
    words(c, 9.35, 4.2, "held by threads", "right", "mutedtext")
    words(c, 9.35, 2.7, "alcohol comes up", "right", ALCOHOL)
    words(c, 9.35, 1.7, "acetic acid sinks", "right", ACID)
