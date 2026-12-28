from _p8_04 import BACK, EDGE, FULL, GREY, MARK, METAL, OIL, OILEDGE, REPEL, figure, page, quad, words

COLOURS = "real"
S = 0.23                                                     # cm of the page for each centimetre of the trough


@figure("p8-04-problem-balance", size=(0.95 * FULL, 3.2), kind="apparatus",
        alt="Five troughs from above, each with a film between the left end and a strip. The strip stands at 30, 25, 20, 15 and 10 centimetres "
            "from the left end. A small disc lies on the film, and the weight that lifts it is 100, 100, 98, 81 and 55 hundredths.")
def balance(c):
    page(c, 0.95 * FULL, 3.2)
    x0, w = 0.35, 5 * S
    words(c, x0 + 15 * S, 7.8, "the film, 5 cm wide", colour=OILEDGE)
    words(c, 10.7, 7.8, "weight that lifts")
    for i, (long, load) in enumerate(((30, 100), (25, 100), (20, 98), (15, 81), (10, 55))):
        y = 6.2 - 1.42 * i
        c.path([(x0 - 0.07, y - 0.07), (x0 + 36 * S + 0.07, y - 0.07), (x0 + 36 * S + 0.07, y + w + 0.07), (x0 - 0.07, y + w + 0.07)], closed=True, color=METAL,
               width=1.2, layer=BACK)
        quad(c, x0, y, x0 + 36 * S, y + w, EDGE, 0.84)
        quad(c, x0, y, x0 + long * S, y + w, OIL, 0.75 - 0.12 * i)
        quad(c, x0 + long * S, y - 0.12, x0 + long * S + 0.14, y + w + 0.12, REPEL, 0, MARK)
        c.circle((x0 + 0.5, y + w / 2), 0.24, color=METAL, width=1.2, fill="white", layer=MARK)
        words(c, x0 + long * S / 2 + 0.38, y + w / 2, f"{long} cm")
        words(c, 10.7, y + w / 2, str(load))
    words(c, x0 + 33.2 * S, 6.2 + w / 2, "clean", colour=EDGE)
    c.segment((x0 + 0.5, 7.42), (x0 + 0.5, 7.05), color=GREY, width=0.6)
    words(c, x0 + 0.5, 7.62, "disc", colour=GREY)
