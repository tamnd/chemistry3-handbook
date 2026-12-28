from _p8_04 import ATTRACT, EDGE, FULL, MARK, METAL, OIL, REPEL, WATER, figure, page, quad, seen, spread, words

COLOURS = "real"
S = 0.045                                                    # cm for each mN/m


@figure("p8-04-pressure-is-a-difference", size=(FULL, 1.95), kind="particles",
        alt="A strip from above between two surfaces. Left of it is a crowd of molecules on the water, right of it is clean water. The "
            "clean side pulls the strip to the right with 73 millinewtons per metre, the covered side pulls to the left with 53. What is "
            "left is 20 to the right, the film pressure.")
def pressure(c):
    page(c, FULL, 1.95)
    m, a, b = 6.73, 1.35, 4.35
    quad(c, 0.1, a, m, b, OIL, 0.86)
    quad(c, m, a, 13.36, b, WATER, 0.8)
    for p in spread(150, 0.25, a + 0.15, m - 0.3, b - 0.15, 0.27, 3):
        if not (2.0 < p[0] < 6.6 and 2.5 < p[1] < 3.25):
            seen(c, p, 0.12)
    quad(c, m - 0.13, a - 0.1, m + 0.13, b + 0.1, METAL, 0.3, MARK, METAL, 0.9)
    y = 2.87
    c.arrow((m - 0.15, y), (m - 0.15 - 53 * S, y), color=ATTRACT, width=2.6)
    c.arrow((m + 0.15, y), (m + 0.15 + 73 * S, y), color=ATTRACT, width=2.6)
    words(c, m - 0.2 - 53 * S, y, "53 mN/m", pos="left")
    words(c, m + 0.2 + 73 * S, y, "73 mN/m", pos="right")
    words(c, 3.3, 4.65, "a layer")
    words(c, 10.0, 4.65, "clean water", colour=EDGE)
    c.arrow((m, 0.8), (m + 20 * S, 0.8), color=REPEL, width=2.6)
    words(c, m + 20 * S + 0.1, 0.8, r"what is left: $\Pi_\mathrm{f}$ = 20 mN/m", pos="right")
    words(c, m - 0.2, 0.8, "the strip feels the difference", pos="left")
