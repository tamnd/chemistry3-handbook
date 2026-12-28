"""T4, Chapter 7: two waters and the mercury of two works."""

from _t4_07 import arrow, BACK, GREY, house, MASS, page, panel, SALT_INK, says, tint, words, works, WRONG

from chb.figlib import FULL, figure

H = 2.9


@figure("t4-07-bay-of-minamata", size=(FULL, H), aspect="auto", kind="map",
        alt="Two sketches of a water. Left: the bay of Minamata with a works for acetaldehyde at the shore and fish in the bay; 1956 first patient, 1974 to 1990 the mud was dug out, 1997 the nets came away. Right: the Wabigoon River with a works for chlorine and soda, and two communities downstream; 1962 mercury cells start, 1970 fishery closed, 1986 settlement.")
def f(c):
    page(c, FULL, H)
    fish = lambda x, y, s=1.0: (c.polygon([(x - 0.3 * s, y), (x - 0.1 * s, y + 0.13 * s), (x + 0.15 * s, y + 0.08 * s), (x + 0.3 * s, y), (x + 0.15 * s, y - 0.08 * s), (x - 0.1 * s, y - 0.13 * s)], fill="#ffffff", color=SALT_INK, width=0.8), c.polygon([(x + 0.27 * s, y), (x + 0.45 * s, y + 0.12 * s), (x + 0.45 * s, y - 0.12 * s)], fill="#ffffff", color=SALT_INK, width=0.8))
    for x0, head in ((0.2, "the bay of Minamata, Japan"), (6.85, "the Wabigoon River, Canada")):
        words(c, x0 + 3.2, 7.0, head)
        c.rounded_rect(x0, 2.6, x0 + 6.4, 6.6, 0.12, fill=tint("#15803D", 0.9), color=GREY, width=0.8)
    c.polygon([(0.25, 2.65), (6.55, 2.65), (6.55, 4.6), (5.6, 5.1), (4.2, 4.7), (3.0, 5.0), (1.8, 4.5), (0.25, 4.3)], fill=tint(SALT_INK, 0.78), color=SALT_INK, width=0.8, layer=2)
    works(c, 2.2, 5.0, 0.6)
    words(c, 4.75, 5.75, ["a works for", "acetaldehyde"])
    arrow(c, [(3.0, 4.95), (3.0, 4.2)], colour=WRONG)
    words(c, 4.0, 4.3, "mercury", colour=WRONG)
    for x, y in ((1.5, 3.5), (3.1, 3.3), (4.9, 3.5), (2.3, 3.0)):
        fish(x, y)
    river = [(6.9, 5.2), (8.0, 4.9), (9.0, 4.1), (10.4, 3.9), (11.4, 3.3), (13.2, 3.1)]
    c.path(river, color=tint(SALT_INK, 0.6), width=13, smooth=True)
    works(c, 7.4, 5.35, 0.55)
    words(c, 10.75, 6.1, ["a works for chlorine", "and soda, for a paper mill"])
    arrow(c, [(8.1, 5.3), (8.1, 4.95)], colour=WRONG)
    words(c, 7.75, 4.05, "mercury", colour=WRONG)
    fish(9.3, 4.05, 0.8)
    fish(11.0, 3.6, 0.8)
    for x, y in ((10.0, 4.4), (11.8, 3.65)):
        house(c, x, y, 0.55)
        house(c, x + 0.4, y, 0.55)
    words(c, 12.0, 4.85, ["Grassy Narrows", "and Whitedog"])
    for x0, rows in ((0.4, (("1956", "the first patient is reported"), ("1974 to 1990", "the mud is dug out"), ("1997", "the nets come away"))), (7.05, (("1962", "the mercury cells start"), ("1970", "the fishery closes, over 9 t gone"), ("1986", "the settlement")))):
        for k, (year, what) in enumerate(rows):
            y = 2.1 - 0.6 * k
            words(c, x0, y, year, pos="right", colour=MASS)
            words(c, x0 + (2.1 if x0 < 1 else 0.95), y, what, pos="right")
    says(c, 13.3, 0.3, "drawn as a scheme")
