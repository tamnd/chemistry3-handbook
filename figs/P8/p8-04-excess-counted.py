from _p8_04 import EDGE, FULL, GREY, WATER, figure, page, quad, soap, words

COLOURS = "real"


@figure("p8-04-excess-counted", size=(0.95 * FULL, 2.45), kind="particles",
        alt="Two columns of water with the same height. The left one ends at the surface: six molecules of soap stand at its top, and "
            "three swim below. The right one is cut out of the inside of the water and holds three. Nine minus three is six.")
def excess(c):
    page(c, 0.95 * FULL, 2.45)
    y0, y1, w = 0.75, 4.35, 2.7
    a, b = 1.4, 6.2
    quad(c, a, y0, a + w, y1, WATER, 0.8)
    c.segment((a, y1), (a + w, y1), color=EDGE, width=1.8)
    quad(c, b - 0.7, y0 - 0.45, b + w + 0.7, y1 + 0.6, WATER, 0.92)
    quad(c, b, y0, b + w, y1, WATER, 0.8)
    for x in (a, b):
        c.path([(x, y1), (x, y0), (x + w, y0), (x + w, y1)], color=GREY, width=1.0, dash="dashed")
    c.segment((b, y1), (b + w, y1), color=GREY, width=1.0, dash="dashed")
    for k in range(6):
        soap(c, (a + 0.225 + 0.45 * k, y1 - 0.09), 90, 0, 0.9, 0.15, bend=8 if k % 2 else -8)
    for x in (a, b):
        for p, q, t in ((0.7, 2.9, 300), (1.9, 2.0, 100), (0.6, 0.9, 20)):
            soap(c, (x + p, y0 + q - 0.2), t, 0, 0.9, 0.15, bend=30)
    words(c, a + w / 2, 0.3, "ends at the surface: 9")
    words(c, b + w / 2, y1 + 0.3, "cut out of the inside: 3")
    words(c, 11.2, 3.0, ["9 − 3 = 6", "is the excess"])
