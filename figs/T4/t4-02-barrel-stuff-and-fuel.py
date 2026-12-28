"""T4, Chapter 2, fig:fed-barrel-stuff-and-fuel. The oil, gas and coal of the world as one bar, and the part that becomes a material."""

from _t4_02 import ENERGY, FULL, GREY, MASS, figure, page, rect, words


@figure("t4-02-barrel-stuff-and-fuel", size=(FULL, 2.5), kind="graph",
        alt="A long bar for all oil, gas and coal. 94 percent is burned, 6 percent is used as stuff. The part with 6 percent is drawn again below, larger: two thirds become the seven carriers, one third becomes "
            "asphalt, lubricants and others.")
def views(c):
    page(c, FULL, 2.5)
    x0, x1 = 0.4, 13.2
    cut = x1 - 30 / 512.7 * (x1 - x0)
    words(c, x0, 5.9, "all oil, gas and coal of one year", pos="right")
    rect(c, x0, 4.3, cut, 5.5, colour=ENERGY, fill=ENERGY, k=0.75)
    rect(c, cut, 4.3, x1, 5.5, colour=MASS, fill=MASS, k=0.45)
    words(c, (x0 + cut) / 2, 4.9, "burned: 94 \\%")
    words(c, (cut + x1) / 2, 4.9, "6 \\%", colour="#FFFFFF")
    a, b = 3.6, x1
    c.segment((cut, 4.3), (a, 2.9), color=GREY, width=0.8, dash="dotted")
    c.segment((x1, 4.3), (b, 2.9), color=GREY, width=0.8, dash="dotted")
    m = a + (b - a) * 2 / 3
    rect(c, a, 1.7, m, 2.9, colour=MASS, fill=MASS, k=0.45)
    rect(c, m, 1.7, b, 2.9, colour=MASS, fill=MASS, k=0.75)
    words(c, (a + m) / 2, 2.3, "two thirds: the carriers", colour="#FFFFFF")
    words(c, (m + b) / 2, 2.3, "one third")
    words(c, (a + m) / 2, 1.1, "plastic, cloth, fertilizer, glue", colour="mutedtext")
    words(c, (m + b) / 2, 1.1, "asphalt and others", colour="mutedtext")
    words(c, 0.4, 2.3, ["used as stuff,", "drawn larger"], pos="right")
