from _p8_04 import EDGE, FULL, GREY, MAIN, MARK, METAL, WATER, figure, page, quad, words

COLOURS = "real"
STEPS = [("about 1882", ["a tin trough", "at home"]), ("1891", ["a letter to", "Rayleigh,", "printed"]), ("1917", ["Langmuir's", "balance holds", "the strip"]),
         ("1932", ["honorary", "doctor"]), ("today", ["two walls and", "a small plate"])]


@figure("p8-04-history-pockels", size=(0.95 * FULL, 2.1), kind="story",
        alt="A line of time with five pictures. About 1882: a tin trough at home. 1891: an envelope, the letter to Rayleigh, printed in "
            "Nature. 1917: a balance that holds the strip, by Langmuir. 1932: a sheet with a seal, the honorary doctor. Today: a trough "
            "with two walls and a small plate.")
def history(c):
    page(c, 0.95 * FULL, 2.1)
    w = 2.54 * 0.95 * FULL
    c.arrow((0.2, 2.35), (w - 0.1, 2.35), color=GREY, width=1.4)
    for k, (when, what) in enumerate(STEPS):
        x, y = 1.3 + 2.55 * k, 3.6
        c.circle((x, 2.35), 0.09, color=EDGE, width=0.8, fill=EDGE, layer=MARK)
        words(c, x, 2.0, when, colour=EDGE)
        for i, t in enumerate(what):
            words(c, x, 1.4 - 0.42 * i, t)
        if k in (0, 4):
            quad(c, x - 0.95, y - 0.45, x + 0.95, y, WATER, 0.7, MAIN)
            c.path([(x - 0.95, y + 0.02), (x - 0.95, y - 0.45), (x + 0.95, y - 0.45), (x + 0.95, y + 0.02)], color=METAL, width=1.5, layer=MAIN)
        if k == 0:
            quad(c, x + 0.2, y - 0.05, x + 0.35, y + 0.2, METAL, 0.4, MARK, METAL, 0.8)
        if k == 1:
            quad(c, x - 0.75, y - 0.5, x + 0.75, y + 0.45, "#F3EAD3", 0.2, MAIN, METAL, 1.0)
            c.path([(x - 0.75, y + 0.45), (x, y - 0.1), (x + 0.75, y + 0.45)], color=METAL, width=1.0, layer=MARK)
        if k == 2:
            c.segment((x, y - 0.5), (x, y + 0.55), color=METAL, width=1.6)
            c.segment((x - 0.75, y + 0.6), (x + 0.75, y + 0.45), color=METAL, width=1.6)
            c.segment((x - 0.75, y + 0.6), (x - 0.75, y - 0.3), color=METAL, width=0.8)
            c.segment((x + 0.75, y + 0.45), (x + 0.75, y + 0.0), color=METAL, width=0.8)
            quad(c, x + 0.5, y - 0.2, x + 1.0, y, METAL, 0.4, MARK, METAL, 0.8)
            c.segment((x - 1.05, y - 0.3), (x - 0.45, y - 0.3), color=EDGE, width=2.2)
        if k == 3:
            quad(c, x - 0.65, y - 0.5, x + 0.65, y + 0.6, "#F3EAD3", 0.2, MAIN, METAL, 1.0)
            for j in range(3):
                c.segment((x - 0.45, y + 0.35 - 0.22 * j), (x + 0.45, y + 0.35 - 0.22 * j), color=GREY, width=0.8, layer=MARK)
            c.circle((x + 0.35, y - 0.28), 0.12, color="#9F1239", width=0.8, fill="#BE123C", layer=MARK)
        if k == 4:
            for q in (-0.55, 0.55):
                quad(c, x + q - 0.07, y - 0.05, x + q + 0.07, y + 0.2, METAL, 0.4, MARK, METAL, 0.8)
            quad(c, x - 0.1, y - 0.12, x + 0.1, y + 0.25, METAL, 0.8, MARK, METAL, 0.8)
            c.segment((x, y + 0.25), (x, y + 0.65), color=METAL, width=0.8)
