"""E3, Chapter 12, fig:mbc-loses-hair. The coat of the casein balls at three pH values, and the net at the end."""

from _e3_12 import (
    FULL,
    WATER,
    casein,
    drop,
    figure,
    page,
    panel,
    words,
)


@figure("e3-12-casein-loses-its-hair", size=(FULL, 2.6), aspect="auto", kind="particles",
        alt="Three panels. At pH 6.6 four balls stand apart, each with a coat of loose chains and minus signs. At about pH 5.2 the "
            "coats lie flat and only a few minus signs are left. At pH 4.6 the balls touch each other in a branched net with drops "
            "of water between them.")
def casein_loses_its_hair(c):
    page(c, FULL, 2.6)
    for k, (ph, says) in enumerate((("pH 6.6", "they push each other off"), ("about pH 5.2", "the push gets weak"), ("pH 4.6", "they hold on in a net"))):
        a, b = 0.15 + 4.45 * k, 4.4 + 4.45 * k
        panel(c, a, 1.0, b, 5.75)
        words(c, (a + b) / 2, 6.15, ph)
        words(c, (a + b) / 2, 0.5, says)
    for x, y in ((1.25, 4.6), (3.3, 4.55), (1.25, 2.2), (3.3, 2.15)):
        casein(c, x, y, 0.42, "long")
    for x, y in ((5.6, 4.6), (7.45, 4.75), (6.55, 3.4), (5.55, 2.1), (7.7, 2.2)):
        casein(c, x, y, 0.42, "flat")
        c.text((x + 0.42, y + 0.55), "$-$", pos="center", gap=0, color=WATER)
    net = ((9.65, 5.05), (10.3, 4.6), (10.95, 4.1), (11.75, 4.2), (12.45, 4.6), (10.75, 3.3), (10.2, 2.75), (9.6, 2.2), (11.4, 2.8), (12.1, 2.4), (12.75, 2.0), (11.05, 2.05), (12.55, 3.8))
    for x, y in net:
        casein(c, x, y, 0.42, "none")
    for x, y in ((9.55, 3.8), (11.45, 5.05), (11.9, 3.35), (10.35, 1.65), (11.95, 1.4), (12.85, 5.2), (12.9, 2.95)):
        drop(c, x, y, 0.12)
