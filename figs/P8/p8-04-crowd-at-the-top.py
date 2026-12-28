from _p8_04 import EDGE, FULL, figure, page, pool, soap, surface, words

COLOURS = "real"
INSIDE = [(1.6, 1.5, 200), (3.4, 0.8, 40), (5.6, 1.9, 300), (7.6, 0.9, 120), (9.7, 1.7, 20), (11.4, 0.8, 160)]


@figure("p8-04-crowd-at-the-top", size=(0.95 * FULL, 1.95), kind="particles",
        alt="Water from the side. At its surface 24 molecules stand side by side, with red heads in the water and yellow tails in the air. "
            "Below them only six molecules swim, far apart and turned in all ways. One arrow leads down from the surface, and one leads "
            "up.")
def crowd(c):
    page(c, 0.95 * FULL, 1.95)
    pool(c, 0.2, 0.2, 12.6, 3.3)
    surface(c, 0.35, 12.45, 3.3, 24, 0, 1.0, 0.15, bend=30, lean=8)
    for x, y, a in INSIDE:
        soap(c, (x, y), a, 0, 1.0, 0.15, bend=30)
    c.arrow((4.2, 2.8), (4.2, 1.7), width=1.3)
    c.arrow((8.3, 1.7), (8.3, 2.8), width=1.3)
    words(c, 12.45, 2.6, "water", pos="left", colour=EDGE)
