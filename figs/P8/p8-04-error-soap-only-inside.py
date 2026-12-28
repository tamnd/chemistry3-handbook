from _p8_04 import FULL, GREY, REPEL, SEAT, cross, figure, glass, hook, page, random, soap, spread, words

COLOURS = "real"


@figure("p8-04-error-soap-only-inside", size=(FULL, 3.4), kind="particles",
        alt="Two rows of three glasses with more and more soap. In the top row, with a cross, the surface stays empty in the first two glasses, "
            "and in the third the water is crowded and the surface gets its first molecules. In the bottom row, with a hook, the surface has "
            "some molecules in the first glass and is full in the second. In the third it is just as full, and more soap is inside.")
def inside(c):
    page(c, FULL, 3.4)
    rnd = random.Random(3)
    for row, (y, top, low) in enumerate(((4.75, (0, 0, 3), (4, 11, 22)), (0.75, (6, 13, 13), (1, 3, 14)))):
        for k in range(3):
            x, w = 4.6 + 3.55 * k, 2.7
            glass(c, x - w / 2, y, x + w / 2, y + 3.1, y + 2.25)
            n = top[k]
            for i in range(n):
                q = x - w / 2 + w * (i + 0.5) / n
                soap(c, (q, y + 2.22), 90 + (0 if n > 10 else rnd.uniform(-20, 20)), 0, 0.5, 0.09, corners=6)
            for p in spread(low[k], x - w / 2 + 0.38, y + 0.38, x + w / 2 - 0.38, y + 1.62, 0.4 if low[k] < 20 else 0.3, 5 + k + 10 * row, 90000):
                soap(c, p, rnd.uniform(0, 360), 0, 0.27, 0.075, corners=4, width=0.9)
        for i, t in enumerate((("the wrong", "idea"), ("what the", "tension tells"))[row]):
            words(c, 0.2, y + 1.7 - 0.45 * i, t, pos="right", colour=(REPEL, SEAT)[row])
        (hook if row else cross)(c, 0.55, y + 2.3)
    c.arrow((3.3, 0.33), (13.0, 0.33), color=GREY, width=1.2)
    words(c, 1.75, 0.33, "more soap", colour=GREY)
