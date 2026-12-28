from _p8_04 import EDGE, FULL, GREY, MAIN, OIL, OILEDGE, WATER, figure, math, page, pool, quad, ripple, soap, tint, words

COLOURS = "real"


def oval(x, y, a, b, n=60):
    return [(x + a * math.cos(2 * math.pi * i / n), y + b * math.sin(2 * math.pi * i / n)) for i in range(n)]


@figure("p8-04-spoon-pond-molecule", size=(FULL, 2.2), kind="three-views",
        alt="Three pictures side by side. Left, a pond with waves and a smooth patch in it. Middle, a single row of molecules on water, "
            "with red heads in the water and yellow tails in the air, 2.5 nanometres high. Right, a flat block with the area A and the "
            "height h, and below it h equals V divided by A.")
def views(c):
    page(c, FULL, 2.2)
    for x, t in ((2.1, "what you see"), (6.4, "what you think of"), (11.35, "what you write")):
        words(c, x, 0.35, t)
    c.path(oval(2.1, 2.9, 2.0, 1.45), closed=True, color=EDGE, width=1.1, fill=tint(WATER, 0.6), layer=MAIN)
    c.path(oval(1.8, 2.7, 1.15, 0.75), closed=True, color=None, fill=tint(WATER, 0.9), layer=MAIN)
    for y in (1.75, 2.05, 2.35, 2.65, 2.95, 3.25, 3.55, 3.85, 4.1):
        for k in range(12):
            x = 0.25 + 0.36 * k + (0.18 if round(y / 0.3) % 2 else 0)
            if ((x - 2.1) / 1.85) ** 2 + ((y - 2.9) / 1.33) ** 2 < 1 and ((x - 1.8) / 1.35) ** 2 + ((y - 2.7) / 0.88) ** 2 > 1:
                c.path(ripple(x - 0.11, x + 0.11, y, 0.045, 1), color=EDGE, width=0.9)
    words(c, 1.8, 2.7, "smooth", colour=EDGE)
    pool(c, 4.5, 1.3, 8.3, 2.5)
    for k in range(9):
        soap(c, (4.76 + 0.41 * k, 2.42), 90, 0, 1.35, 0.17, corners=15, bend=6 if k % 2 else -6)
    c.arrow((8.42, 3.2), (8.42, 3.98), width=1.0)
    c.arrow((8.42, 3.2), (8.42, 2.3), width=1.0)
    words(c, 8.45, 3.2, "2.5 nm", pos="right")
    words(c, 6.4, 1.65, "water", colour=EDGE)
    x0, x1, y, h, dx, dy = 10.6, 12.3, 3.0, 0.25, 0.75, 0.6
    quad(c, x0, y, x1, y + h, OIL, 0.45, MAIN, OILEDGE)
    c.path([(x0, y + h), (x1, y + h), (x1 + dx, y + h + dy), (x0 + dx, y + h + dy)], closed=True, color=OILEDGE, width=1.0,
           fill=tint(OIL, 0.7), layer=MAIN)
    c.path([(x1, y), (x1 + dx, y + dy), (x1 + dx, y + h + dy), (x1, y + h)], closed=True, color=OILEDGE, width=1.0, fill=tint(OIL, 0.2),
           layer=MAIN)
    words(c, (x0 + x1 + dx) / 2, y + h + dy / 2, "$A$")
    words(c, x0 - 0.12, y + h / 2, "$h$", pos="left")
    words(c, 11.6, 4.35, "$V = Ah$", colour=GREY)
    words(c, 11.6, 1.75, r"$h = \dfrac{V}{A}$")
