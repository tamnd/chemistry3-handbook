from _p8_03 import EDGE, METAL, STRUT, WATER, box, page, tint

from chb.figlib import FILL, FULL, MAIN, MARK, figure

COLOURS = "real"


@figure("p8-03-problem-sponge", size=(0.9 * FULL, 2.7), kind="drawing",
        alt="A dry sponge stands in a dish of water. A ruler beside it goes from 0 at the level of the water to 15 centimetres at the top of "
            "the sponge. Three groups of upright holes are drawn, 1 millimetre, 0.2 millimetre and 0.05 millimetre wide.")
def sponge(c):
    page(c, 0.9 * FULL, 2.7)
    y, top, x0, x1 = 1.15, 5.65, 3.0, 9.6
    box(c, 2.5, 0.55, 11.4, y, WATER, 0.7)
    c.segment((2.5, y), (x0, y), color=EDGE, width=1.3)
    c.segment((x1, y), (11.4, y), color=EDGE, width=1.3)
    c.path([(x0, 0.55), (x1, 0.55), (x1, top), (x0, top)], closed=True, color="#946200", width=1.2, fill=tint("#E3B341", 0.55), layer=FILL)
    for x, n, w, step, words in ((4.1, 2, 0.34, 0.75, "1 mm"), (6.3, 4, 0.12, 0.36, "0.2 mm"), (8.5, 7, 0.045, 0.2, "0.05 mm")):
        for i in range(n):
            u = x + (i - (n - 1) / 2) * step
            c.path([(u - w / 2, 0.6), (u + w / 2, 0.6), (u + w / 2, top), (u - w / 2, top)], closed=True, color="#946200", width=0.5, fill="#FFFFFF", layer=MAIN)
        c.text((x, top + 0.35), STRUT + words)
    c.segment((2.05, y), (2.05, top), color=METAL, width=1.0, layer=MARK)
    for k in range(4):
        h = y + (top - y) * k / 3
        c.segment((1.9, h), (2.2, h), color=METAL, width=1.0, layer=MARK)
        c.text((1.8, h), STRUT + f"{5 * k} cm", pos="left")
    c.text((10.5, 0.85), STRUT + "water")
