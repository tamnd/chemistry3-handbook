"""T4, Chapter 7: the soda ash of 2024 as 73 squares."""

from _t4_07 import GONE, GREY, MASS, page, SALT_INK, says, SODA_INK, tint, words

from chb.figlib import FULL, figure

H = 2.2


@figure("t4-07-soda-from-the-ground", size=(FULL, H), aspect="auto", kind="graph",
        alt="73 squares, each one million tonnes of soda ash in 2024. 12 for the United States, 11 for Turkey and 1 for all other places with soda in the ground, together 24 dug out. 49 were made in works.")
def f(c):
    page(c, FULL, H)
    kinds = [SALT_INK] * 12 + [SODA_INK] * 11 + [GONE] + [GREY] * 49
    assert len(kinds) == 73
    for k, ink in enumerate(kinds):
        col, row = divmod(k, 6)
        x, y = 0.6 + 0.58 * col + (0.35 if k > 23 else 0), 4.3 - 0.58 * row
        c.polygon([(x, y), (x + 0.5, y), (x + 0.5, y - 0.5), (x, y - 0.5)], fill=tint(ink, 0.55), color=ink, width=0.7)
    words(c, 1.75, 4.8, "from the ground: 24")
    words(c, 5.6, 4.8, "made in works: 49")
    for y, text, ink in ((3.9, "United States, 12", SALT_INK), (3.2, "Turkey, 11", SODA_INK), (2.5, "all others that dig, 1", GONE), (1.8, "works in the world, 49", GREY)):
        c.polygon([(9.1, y - 0.15), (9.4, y - 0.15), (9.4, y + 0.15), (9.1, y + 0.15)], fill=tint(ink, 0.55), color=ink, width=0.7)
        words(c, 9.65, y, text, pos="right")
    words(c, 4.2, 0.35, "one square: one million tonnes in 2024")
    says(c, 13.3, 0.35, "counted, an estimate")
