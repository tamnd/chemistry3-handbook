from _p8_04 import EDGE, FULL, GLASS, GREY, MAIN, METAL, figure, page, pool, quad, soap, words

COLOURS = "real"
LONG, R, STEP = 0.36, 0.075, 0.185


def coat(c, x, y0, y1, n, side):
    """n layers on one face of the plate, from y0 to y1. Layer 1 has its heads on the glass."""
    pair = LONG + 2 * R
    k = 0
    while y0 + STEP * (k + 0.5) < y1:
        y = y0 + STEP * (k + 0.5)
        for j in range(n):
            inner = x + side * (pair * j + 0.02)
            if j % 2 == 0:
                soap(c, (inner + side * R, y), 0 if side > 0 else 180, 0, LONG, R, corners=5, width=0.9)
            else:
                soap(c, (inner + side * (pair - R), y), 180 if side > 0 else 0, 0, LONG, R, corners=5, width=0.9)
        k += 1


@figure("p8-04-dip-and-lift", size=(FULL, 2.75), kind="particles",
        alt="Three pictures of a plate of glass in the surface of water, with a layer on the water. First, up: above the water the plate has "
            "one layer with the heads on the glass. Second, down: below the water a second layer lies on the first, tails on tails, heads "
            "outside. Third, up again: above the water a third layer lies on the second, heads on heads, tails outside.")
def dip(c):
    page(c, FULL, 2.75)
    y, b, top = 3.5, 0.95, 6.1
    for k, (name, up, low) in enumerate((("1. up", 1, 0), ("2. down", 1, 2), ("3. up again", 3, 2))):
        x = 2.25 + 4.48 * k
        pool(c, x - 2.15, b, x + 2.15, y)
        quad(c, x - 0.13, b + 0.35, x + 0.13, top, GLASS, 0.5, MAIN, METAL, 0.9)
        for side in (-1, 1):
            coat(c, x + side * 0.13, y + 0.1, top, up, side)
            coat(c, x + side * 0.13, b + 0.35, y - 0.1, low, side)
            edge = 0.13 + max(up, low) * (LONG + 2 * R) + 0.12
            q = 2.08
            while q > edge:
                soap(c, (x + side * q, y - 0.04), 90, 0, LONG, R, corners=5, width=0.9)
                q -= STEP
        d = -1 if k == 1 else 1
        c.arrow((x + 1.85, 5.25 - 0.45 * d), (x + 1.85, 5.25 + 0.45 * d), color=GREY, width=2.0)
        words(c, x, 0.5, name)
        words(c, x, 6.5, f"{max(up, low)} layer" + ("s" if k else ""), colour=EDGE)
