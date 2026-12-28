from _p8_04 import EDGE, FULL, GREY, WATER, figure, page, quad, scale, seen, spread, words

COLOURS = "real"
S = 0.4                                                      # cm for each nanometre


@figure("p8-04-flat-gas", size=(0.95 * FULL, 2.5), kind="particles",
        alt="Left, a square of water, 14 nanometres wide, from above. Twenty small green circles lie in it by chance, far from each "
            "other. Right, one molecule with the square of 10 square nanometres that belongs to it, and beside it the 0.2 square "
            "nanometres that it stands on.")
def gas(c):
    page(c, 0.95 * FULL, 2.5)
    x, y, w = 0.3, 0.3, 14 * S
    quad(c, x, y, x + w, y + w, WATER, 0.82, edge=EDGE)
    n = round(14 * 14 / 10)
    assert n == 20
    for p in spread(n, x + 0.2, y + 0.2, x + w - 0.2, y + w - 0.2, 0.42, 11):
        seen(c, p, 0.25 * S)
    a, b, g = 8.0, 2.6, 10 ** 0.5 * S
    quad(c, a, b, a + g, b + g, WATER, 0.82, edge=EDGE)
    seen(c, (a + g / 2, b + g / 2), 0.25 * S)
    words(c, a + g + 0.3, b + g / 2, ["room for one molecule:", "10 nm²"], pos="right")
    q = 0.2 ** 0.5 * S
    quad(c, a + g / 2 - q / 2, 1.6, a + g / 2 + q / 2, 1.6 + q, "#15803D", 0.3, edge="#15803D")
    words(c, a + g + 0.3, 1.68, "it stands on 0.2 nm²", pos="right")
    scale(c, a, 4.9, S, "2 nm", 2)
    words(c, a + g + 0.3, 5.0, "20 molecules", pos="right", colour=GREY)
