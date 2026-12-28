from _p8_04 import EDGE, FULL, GREY, MAIN, MARK, METAL, WATER, figure, page, quad, soap, words

COLOURS = "real"


@figure("p8-04-modern-trough", size=(0.95 * FULL, 2.0), kind="apparatus",
        alt="A flat trough from the side, full of water. Two walls touch the surface and move towards each other. Between them stands a "
            "row of molecules. In the middle a small plate hangs from a balance into the surface.")
def modern(c):
    page(c, 0.95 * FULL, 2.0)
    x0, x1, b, t, m = 0.6, 12.2, 0.75, 1.75, 6.4
    c.path([(x0 - 0.3, b - 0.3), (x1 + 0.3, b - 0.3), (x1 + 0.3, t), (x1, t), (x1, b), (x0, b), (x0, t), (x0 - 0.3, t)], closed=True,
           color=METAL, width=1.0, fill="#EEF0F2", layer=MAIN)
    quad(c, x0, b, x1, t + 0.05, WATER, 0.75)
    c.segment((x0, t + 0.05), (x1, t + 0.05), color=EDGE, width=1.2, layer=MAIN)
    for k in range(15):
        x = 3.35 + 0.436 * k
        if abs(x - m) > 0.2:
            soap(c, (x, t), 90, 0, 0.55, 0.11, corners=7, bend=6 if k % 2 else -6)
    for x, d in ((2.8, 1), (10.0, -1)):
        quad(c, x - 0.2, t - 0.12, x + 0.2, t + 0.75, METAL, 0.45, MARK, METAL, 0.9)
        c.arrow((x, t + 1.1), (x + 0.95 * d, t + 1.1), color=GREY, width=1.4)
        words(c, x, t + 1.45, "wall")
    quad(c, m - 0.09, t - 0.35, m + 0.09, t + 0.75, "#FFFFFF", 0, MARK, METAL, 1.0)
    c.segment((m, t + 0.75), (m, 4.0), color=METAL, width=0.9)
    quad(c, m - 0.9, 4.0, m + 0.9, 4.75, METAL, 0.75, MAIN, METAL, 1.0)
    words(c, m, 4.37, "balance")
    words(c, m + 0.25, 3.3, "plate", pos="right")
    words(c, 1.6, 1.25, "water", colour=EDGE)
    words(c, x1 + 0.2, 0.2, "Teflon", pos="left", colour=GREY)
