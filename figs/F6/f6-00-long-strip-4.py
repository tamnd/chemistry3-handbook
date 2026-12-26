"""F6, front matter, fig:f6-long-strip-4. From 1800 to 1860, with the words and the dates of the chapters."""

from _f6_00 import FULL, H, draw, figure

EUROPE = [
    (1803, "1803", "Dalton reads his first table of weights", 6),
    (1809, "1809", "Gay-Lussac: gases join in simple volumes", 6),
    (1811, "1811", "Avogadro: equal volumes, equal numbers", 6),
    (1815, "1815", "Prout prints whole numbers, without his name", 6),
    (1819, "1819", "Dulong and Petit", 6),
    (1822, "1822", "Stodart and Faraday copy the steel of India", 1),
    (1848, "1848", "Pasteur sorts crystals", 8),
    (1856, "1856", "Perkin finds a violet", 10),
    (1858, "1858", "Couper and Kekulé join carbon to carbon", 8),
    (1858.1, "1858", "Cannizzaro's letter", 7),
    (1860, "3 to 5 September 1860", "Karlsruhe", 7),
]
OTHERS = [
    (1824, "about 1824", "enslaved people dig platinum in the Chocó, Colombia", 6),
    (1830, "1830", "saltpetre leaves the desert, and Crookes counts 1000 tons", 12),
    (1860, "1860", "a commission in Calcutta asks about the growers of indigo", 10),
]


@figure("f6-00-long-strip-4", size=(FULL, H), aspect="auto", kind="story",
        alt=("A time line that runs down, from 1800 to 1860, with Europe on the left and other places on the right. Left: 1803, 1809, "
             "1811, 1815, 1819, 1822, 1848, 1856, 1858, 1858, 3 to 5 September 1860. Right: about 1824, 1830, 1860."))
def strip(c):
    draw(c, 1800, 1860, (1800, 1810, 1820, 1830, 1840, 1850, 1860), EUROPE, OTHERS)
