"""O3, Chapter 3: two level loan."""

from _o3_03_draw import FULL, page, EMPTY_INK, FULL_INK, GREY, level, model, words, figure


@figure("o3-03-two-level-loan", size=(FULL, 2.5), aspect="auto", kind="energy-profile",
        alt="Four levels, a model. In the middle column the full level of one bond with two electrons lies low and the empty "
            "partner of the other bond lies high. After they meet, the full level lies a little lower and still has two "
            "electrons, the empty one lies a little higher and stays empty.")
def two_level_loan(c):
    page(c, FULL, 2.5)
    c.arrow((0.55, 0.9), (0.55, 5.9), color="ink", width=0.9)
    words(c, 0.75, 5.8, "energy", pos="right")
    level(c, 1.6, 3.7, 1.9, colour=FULL_INK)
    words(c, 2.65, 1.2, "$\\sigma$ of one C$-$H", FULL_INK)
    level(c, 9.9, 12.0, 4.7, colour=EMPTY_INK)
    words(c, 10.95, 5.1, "$\\sigma^*$ of the other C$-$H", EMPTY_INK)
    level(c, 5.7, 7.9, 1.35, colour=FULL_INK, width=2.4)
    level(c, 5.7, 7.9, 5.25, colour=EMPTY_INK, width=2.4)
    for a, b in (((3.7, 1.9), (5.7, 1.35)), ((9.9, 4.7), (7.9, 1.35)), ((3.7, 1.9), (5.7, 5.25)), ((9.9, 4.7), (7.9, 5.25))):
        c.segment(a, b, color=GREY, width=0.7, dash="dashed")
    for x, y in ((2.65, 1.9), (6.8, 1.35)):
        for s in (-1, 1):
            c.arrow((x + 0.16 * s, y - 0.32 * s), (x + 0.16 * s, y + 0.36 * s), color="ink", width=1.0)
    words(c, 6.8, 5.6, "still empty", EMPTY_INK)
    words(c, 6.8, 0.75, "sinks a little: this is the gain", FULL_INK)
    words(c, 2.65, 5.0, "before", "mutedtext")
    words(c, 6.8, 3.3, "together", "mutedtext")
    words(c, 10.95, 1.9, "before", "mutedtext")
    model(c, 13.35, 6.0)
