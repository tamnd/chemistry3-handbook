from _p8_04 import EDGE, FULL, GREY, MAIN, MARK, METAL, OIL, WATER, figure, page, quad, words

COLOURS = "real"
S = 11.2 / 70                                                # cm of the page for each cm of the trough


@figure("p8-04-pockels-trough", size=(FULL, 2.6), kind="apparatus",
        alt="A long flat trough from above and from the side, drawn to scale: 70 centimetres long, 5 wide, 2 deep, full to the brim. A "
            "strip of tin lies across it and touches the water. Left of the strip is the surface with a little fat, right of it a clean "
            "one. A balance above the left part holds a small disc on the water, with weights on its other arm.")
def trough(c):
    page(c, FULL, 2.6)
    x0, x1 = 1.1, 1.1 + 70 * S
    y0, y1, st = 0.95, 0.95 + 5 * S, x0 + 42 * S
    quad(c, x0, y0, st, y1, OIL, 0.75)
    quad(c, st, y0, x1, y1, WATER, 0.78)
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=METAL, width=2.0, layer=MAIN)
    quad(c, st - 0.12, y0 - 0.15, st + 0.12, y1 + 0.15, METAL, 0.4, MARK, METAL, 0.8)
    words(c, x0 + 1.9, (y0 + y1) / 2, "with a little fat")
    words(c, (st + x1) / 2, (y0 + y1) / 2, "clean", colour=EDGE)
    c.arrow((x0, 0.6), (x1, 0.6), color=GREY, width=0.8, both=True)
    words(c, (x0 + x1) / 2, 0.3, "70 cm", colour=GREY)
    c.arrow((x1 + 0.25, y0), (x1 + 0.25, y1), color=GREY, width=0.8, both=True)
    words(c, x1 + 0.3, (y0 + y1) / 2, "5 cm", pos="right", colour=GREY)
    b, t = 2.75, 2.75 + 2 * S
    quad(c, x0, b, x1, t, WATER, 0.7)
    c.path([(x0, t), (x0, b), (x1, b), (x1, t)], color=METAL, width=2.0, layer=MAIN)
    c.segment((x0, t), (st, t), color="#946200", width=2.0, layer=MAIN)
    c.segment((st, t), (x1, t), color=EDGE, width=1.0, layer=MAIN)
    quad(c, st - 0.12, t - 0.02, st + 0.12, t + 0.22, METAL, 0.4, MARK, METAL, 0.8)
    words(c, x1 + 0.3, (b + t) / 2, "2 cm", pos="right", colour=GREY)
    c.arrow((x1 + 0.25, b), (x1 + 0.25, t), color=GREY, width=0.8, both=True)
    words(c, st, t + 0.5, "strip")
    c.arrow((st + 1.7, t + 0.45), (st + 0.7, t + 0.45), color=GREY, width=1.2)
    d, h, m = 2.6, 5.5, 4.4                                  # the balance: disc, beam, stand
    c.segment((d, h), (2 * m - d, h), color=METAL, width=2.0, layer=MAIN)
    c.segment((m, t + 0.6), (m, h), color=METAL, width=2.0, layer=MAIN)
    c.segment((m - 0.6, t + 0.6), (m + 0.6, t + 0.6), color=METAL, width=2.0, layer=MAIN)
    c.circle((m, h), 0.08, color=METAL, width=0.8, fill=METAL, layer=MARK)
    c.segment((d, h), (d, t + 0.06), color=METAL, width=0.8, layer=MAIN)
    c.segment((d - 0.17, t + 0.05), (d + 0.17, t + 0.05), color=METAL, width=2.6, layer=MARK)
    p = 2 * m - d
    c.path([(p, h), (p - 0.45, h - 0.85), (p + 0.45, h - 0.85), (p, h)], color=METAL, width=0.7, layer=MAIN)
    c.segment((p - 0.55, h - 0.85), (p + 0.55, h - 0.85), color=METAL, width=2.0, layer=MAIN)
    for q, g in ((-0.2, 0.32), (0.15, 0.22)):
        quad(c, p + q - 0.12, h - 0.83, p + q + 0.12, h - 0.83 + g, METAL, 0.3, MARK, METAL, 0.7)
    words(c, d - 0.3, t + 0.5, "disc, 6 mm", pos="left")
    words(c, p + 0.75, h - 0.6, "weights", pos="right")
    words(c, 13.2, 5.9, "the balance is drawn larger", pos="left", colour=GREY)
    words(c, 13.2, 4.6, "from the side", pos="left", colour=GREY)
    words(c, 13.2, 2.15, "from above", pos="left", colour=GREY)
