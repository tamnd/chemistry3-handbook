"""E4, Chapter 13: the paper for the balance of the slow wheel, and the board of the journey of an atom."""

# names
from _e4_lng import (AIR, BACK, BLUE, CALC, CLAY, COAL, FILL, FULL, GREY, LINE, MAIN, MARK, MELT, METAL, OLIV, PLAG, W, WRONG, arrow, card, figure, page, rect, says, tint, volcano, words)
# end


@figure("e4-13-lab-paper-for-the-balance", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="An empty scale from 0 to 120 million tonnes of carbon a year with room for five bars: down with the plates, volcanoes above plates, ridges and islands, soils and lakes, and up altogether. One bar is drawn as an example, from 40 to 114.")
def paper(c):
    page(c, FULL, 2.6)
    b0, b1, y0, y1 = 4.6, W - 0.6, 1.4, 6.1
    px = lambda v: b0 + (b1 - b0) * v / 120  # noqa: E731
    for v in range(0, 121, 10):
        c.segment((px(v), y0), (px(v), y1), color="light", width=0.9 if v % 20 == 0 else 0.5, layer=BACK)
        if v % 20 == 0:
            words(c, px(v), y0 - 0.32, str(v))
    c.segment((b0, y0), (b1, y0), color=LINE, width=1.0)
    names = ("down with the plates", "volcanoes above plates", "ridges and islands", "soils, springs, lakes", "up, all together")
    h = (y1 - y0) / 5
    for k, t in enumerate(names):
        y = y1 - (k + 0.5) * h
        words(c, b0 - 0.2, y, t, pos="left", gap=0)
        c.segment((b0, y - h / 2), (b1, y - h / 2), color="light", width=0.6, layer=BACK)
    y = y1 - 0.5 * h
    rect(c, px(40), y - 0.22, px(114), y + 0.22, colour=CALC, width=1.2, fill=tint(CALC, 0.6), layer=MAIN)
    words(c, px(77), y, "from 40 to 114", gap=0)
    words(c, (b0 + b1) / 2, y0 - 0.75, "million tonnes of carbon a year", colour="mutedtext")


PLACES = {1: (6.65, 6.55, ["air and sea"], BLUE), 2: (2.5, 4.4, ["limestone on", "the sea floor"], CALC), 3: (2.5, 6.55, ["limestone", "on land"], CALC), 4: (6.65, 4.4, ["black mud"], COAL),
          5: (2.5, 1.55, ["in the plate,", "deep down"], METAL), 6: (10.8, 6.55, ["a volcano"], MELT), 7: (10.8, 1.55, ["the deep", "mantle"], WRONG)}


@figure("e4-13-lab-board", size=(FULL, 3.1), aspect="auto", kind="drawing",
        alt="The board of the game with seven places. 1 air and sea, 2 limestone on the sea floor, 3 limestone on land, 4 black mud, 5 in the plate, 6 a volcano, 7 the deep mantle. Arrows show the digits: from 1 with 0 to 7 to 2, with 8 or 9 to 4. From 2 with 0 to 5, with 1 to 3. From 3 and from 4 with 0 to 1. From 5 with 0 to 4 to 6, with 5 to 9 to 7. From 7 with 0 to 6. From 6 always to 1. With any other digit the atom stays.")
def board(c):
    page(c, FULL, 3.1)
    w, h = 1.4, 0.55
    for n, (x, y, t, colour) in PLACES.items():
        card(c, x - w, y - h, x + w, y + h, t, colour=colour)
        c.circle((x - w, y + h), 0.24, fill="#ffffff", color=colour, width=1.4, layer=MARK)
        words(c, x - w, y + h, str(n), gap=0)

    def go(a, b, word, x, y):
        arrow(c, *a, *b, colour=GREY, width=1.8)
        words(c, x, y, word, gap=0)

    P = {k: v[:2] for k, v in PLACES.items()}
    go((P[1][0] - w - 0.02, P[1][1] - 0.3), (P[2][0] + w + 0.1, P[2][1] + 0.35), "0 to 7", 4.1, 5.72)
    go((P[1][0], P[1][1] - h - 0.05), (P[4][0], P[4][1] + h + 0.1), "8, 9", 6.2, 5.5)
    go((P[4][0] + 0.5, P[4][1] + h + 0.05), (P[1][0] + 0.5, P[1][1] - h - 0.1), "0", 7.4, 5.5)
    go((P[2][0], P[2][1] + h + 0.05), (P[3][0], P[3][1] - h - 0.1), "1", 2.25, 5.5)
    go((P[3][0] + w + 0.05, P[3][1] + 0.1), (P[1][0] - w - 0.35, P[1][1] + 0.1), "0", 4.55, 6.95)
    go((P[2][0], P[2][1] - h - 0.05), (P[5][0], P[5][1] + h + 0.1), "0", 2.25, 3.0)
    c.path([(P[5][0] + w + 0.05, P[5][1] + 0.3), (8.9, P[5][1] + 0.3), (8.9, 5.35), (P[6][0] - w + 0.15, P[6][1] - h - 0.1)], arrow="->", color=GREY, width=1.8, layer=MARK)
    words(c, 6.65, P[5][1] + 0.62, "0 to 4", gap=0)
    go((P[5][0] + w + 0.05, P[5][1] - 0.15), (P[7][0] - w - 0.1, P[7][1] - 0.15), "5 to 9", 6.65, 1.05)
    go((P[7][0], P[7][1] + h + 0.05), (P[6][0], P[6][1] - h - 0.1), "0", 11.1, 4.0)
    go((P[6][0] - w - 0.05, P[6][1]), (P[1][0] + w + 0.1, P[1][1]), "always", 8.65, 6.0)
    says(c, W - 0.2, 0.33, "invented rules")
