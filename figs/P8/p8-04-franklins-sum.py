from _p8_04 import EDGE, FULL, GREY, MAIN, OIL, OILEDGE, WATER, figure, math, page, pool, quad, spoon, tint, words

COLOURS = "real"


@figure("p8-04-franklins-sum", size=(0.95 * FULL, 1.95), kind="drawing",
        alt="A division in three pictures. A spoon of oil, 5 millilitres, not more than a tea spoonful. Divided by a calm patch on a pond, "
            "2000 square metres, perhaps half an acre. Equals a thin film on water, 2.5 nanometres, a number that he did not write.")
def sums(c):
    page(c, 0.95 * FULL, 1.95)
    a, b, d = 2.0, 6.4, 10.85
    spoon(c, a - 0.6, 3.45, 1.1)
    c.path([(b + 1.75 * math.cos(t / 20 * math.pi), 3.4 + 0.7 * math.sin(t / 20 * math.pi)) for t in range(40)], closed=True, color=EDGE,
           width=1.1, fill=tint(WATER, 0.8), layer=MAIN)
    pool(c, d - 1.6, 2.75, d + 1.6, 3.4)
    quad(c, d - 1.6, 3.4, d + 1.6, 3.5, OIL, 0.2, MAIN, OILEDGE, 0.6)
    c.arrow((d - 1.0, 4.35), (d - 1.0, 3.53), width=1.0)
    c.arrow((d - 1.0, 2.55), (d - 1.0, 3.37), width=1.0)
    for x, t in (((a + b) / 2 + 0.15, r"$\div$"), ((b + d) / 2 + 0.05, "$=$")):
        words(c, x, 3.4, t)
    for x, n, say, who in ((a, "5 mL", "“not more than", "a tea spoonful”"), (b, "2000 m²", "“perhaps", "half an acre”"),
                           (d, "2.5 nm", "he did not", "write this")):
        words(c, x, 1.9, n)
        words(c, x, 0.9, [say, who], colour=GREY)
