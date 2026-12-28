"""E3, Chapter 8. The same ring four times."""

from _e3_08 import BRIGHT, BROWN, FULL, PINK, PURPLE, figure, lines, page, side, swatch, words


@figure("e3-08-one-ring-four-colours", size=(FULL, 2.7), aspect="auto", kind="structure",
        alt="The haem from the side four times, with a histidine below the iron. Nobody above the iron two plus is purple, "
             "oxygen above it is bright red, water above iron three plus is brown, and NO is pink. A field of colour stands "
             "under each.")
def one_ring_four_colours(c):
    page(c, FULL, 2.7)
    for x, guest, charge, color, name, top, who in ((1.75, None, "2+", PURPLE, "purple", "nobody", "deoxymyoglobin"), (5.05, "O2", "2+", BRIGHT, "bright red", "oxygen", "oxymyoglobin"),
                                                    (8.4, "H2O", "3+", BROWN, "brown", "water", "metmyoglobin"), (11.7, "NO", "2+", PINK, "pink", "NO", "with NO, as in ham")):
        words(c, x, 6.4, top)
        side(c, x, 4.5, 1.1, guest, charge)
        words(c, x, 2.15, who, size="small")
        swatch(c, x, 1.45, color, 2.2, 0.6)
        words(c, x, 0.8, name)
