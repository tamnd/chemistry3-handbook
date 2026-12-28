from _p8_04 import CH2, FULL, GREY, acid, figure, page, pool, scale, words

COLOURS = "real"
S = 2.0                                                      # cm for each nanometre
LONG, WIDE = 2.3, 0.48                                       # nm: the stretched molecule and its thickness


@figure("p8-04-stand-or-lie", size=(0.95 * FULL, 2.45), kind="structure",
        alt="The molecule of stearic acid two times on water, to the same scale. Left it lies along the surface and covers 2.3 by 0.48 "
            "nanometres, 1.1 square nanometres. Right it stands with its head in the water and covers 0.22 square nanometres.")
def stand(c):
    page(c, 0.95 * FULL, 2.45)
    y = 0.95
    assert round(LONG * WIDE, 1) == 1.1 and CH2 * 17 < LONG
    pool(c, 0.2, 0.3, 6.2, y)
    pool(c, 7.4, 0.3, 11.4, y)
    acid(c, (1.15, y + 0.2), 0, 18, S, width=2.0)
    a, b = 1.15 - 0.17 * S, 1.15 - 0.17 * S + LONG * S
    c.arrow((a, 1.75), (b, 1.75), color=GREY, width=0.9, both=True)
    words(c, (a + b) / 2, 2.05, "2.3 nm long, 0.48 nm wide")
    words(c, (a + b) / 2, 0.55, "covers 1.1 nm²")
    acid(c, (9.4, y - 0.05), 90, 18, S, width=2.0)
    w = 0.22 ** 0.5 * S
    for q in (-w / 2, w / 2):
        c.segment((9.4 + q, y - 0.35), (9.4 + q, 5.9), color=GREY, width=0.7, dash="dashed")
    words(c, 10.1, 3.4, ["stands on", "0.22 nm²"], pos="right")
    scale(c, 0.8, 4.4, S)
