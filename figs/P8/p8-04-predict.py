from _p8_04 import CH2, FULL, acid, figure, page, scale, words

COLOURS = "real"
ROWS = [("palmitic acid", 16), ("stearic acid", 18), ("cerotic acid", 26)]


@figure("p8-04-predict", size=(0.95 * FULL, 1.75), kind="structure",
        alt="Three molecules below each other, each with a red head on the left and a zigzag tail to the right. Palmitic acid has 16 "
            "carbon atoms, stearic acid 18, and cerotic acid 26. The last tail is about one and a half times as long as the first. A bar "
            "shows one nanometre.")
def predict(c):
    page(c, 0.95 * FULL, 1.75)
    s, x = 2.45, 4.1
    for k, (name, n) in enumerate(ROWS):
        y = 3.75 - 1.05 * k
        words(c, 0.1, y, [name, f"{n} carbon atoms"], pos="right")
        acid(c, (x, y), 0, n, s, width=1.8)
    assert x + CH2 * 25 * s < 2.54 * 0.95 * FULL
    scale(c, x, 0.55, s)
