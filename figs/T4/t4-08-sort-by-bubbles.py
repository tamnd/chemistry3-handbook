"""T4, Chapter 8: two grains in one bath, and only one has a coat"""

from _t4_08 import arrow, GREY, math, page, POTASH_INK, RIGHT, SALT_INK, says, tint, water, words

from chb.figlib import FULL, figure

H = 2.8


@figure("t4-08-sort-by-bubbles", size=(FULL, H), aspect="auto", kind="particles",
        alt="Left: a violet grain of potassium chloride. On its faces sit molecules with a round head on the crystal and a long tail outwards; two bubbles hold on to the tails, and an arrow points up. Right: a blue-grey grain of table salt in the same water, without molecules on it, and an arrow points down. Below, the sizes: head 0.143 nanometres, potassium ion 0.135, sodium ion 0.10.")
def f(c):
    page(c, FULL, H)
    water(c, 0.2, 1.5, 13.25, 6.6, SALT_INK, 0.92)


    def grain(x, y, ink, big, small):
        for i in range(5):
            for j in range(4):
                plus = (i + j) % 2 == 0
                c.circle((x + 0.42 * i, y + 0.42 * j), big if plus else 0.24, fill=tint(ink if plus else "#4D7C0F", 0.45), color="ink", width=0.5)


    def soap(x, y, dx, dy):
        q = (x + 0.95 * dx, y + 0.95 * dy)
        pts = [(x + dx * 0.95 * k / 8 + dy * 0.05 * (-1) ** k, y + dy * 0.95 * k / 8 + dx * 0.05 * (-1) ** k) for k in range(1, 9)]
        c.path([(x, y)] + pts, color="#92400E", width=1.3)
        c.circle((x, y), 0.16, fill=RIGHT, color="ink", width=0.5)


    gx, gy = 2.6, 2.7
    grain(gx, gy, POTASH_INK, 0.2, 0.2)
    for k in (0, 2, 4):
        soap(gx + 0.42 * k, gy + 1.7, 0, 1)
        soap(gx + 0.42 * k, gy - 0.42, 0, -0.75)
    for k in (0, 2):
        soap(gx - 0.42, gy + 0.42 * k + 0.42, -1, 0)
        soap(gx + 2.1, gy + 0.42 * k + 0.42, 1, 0)
    for x, y, r in ((3.45, 5.75, 0.55), (1.0, 3.55, 0.5), (5.9, 3.45, 0.5)):
        c.circle((x, y), r, fill="#ffffff", color=SALT_INK, width=1.1)
        words(c, x, y, "air", colour=SALT_INK)
    arrow(c, [(5.6, 4.6), (5.6, 6.0)], colour=RIGHT, width=2.0)
    words(c, 5.85, 5.5, "rides up", pos="right", colour=RIGHT)
    grain(9.3, 2.7, SALT_INK, 0.13, 0.2)
    arrow(c, [(11.8, 4.2), (11.8, 2.6)], colour=GREY, width=2.0)
    words(c, 12.0, 3.4, "sinks", pos="right", colour=GREY)
    words(c, 10.15, 5.0, ["the heads do not fit,", "so no coat and no bubble"], colour=GREY)
    words(c, 3.45, 1.1, "potassium chloride, with a coat", colour=POTASH_INK)
    words(c, 10.15, 1.1, "table salt", colour=SALT_INK)
    c.circle((7.35, 2.35), 0.16, fill=RIGHT, color="ink", width=0.5)
    words(c, 7.35, 1.9, "head", colour=RIGHT)
    says(c, 13.3, 0.35, "drawn, the sizes do not belong together")
