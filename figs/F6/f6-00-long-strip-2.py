"""F6, front matter, fig:f6-long-strip-2. From 200 to 1600, with the words and the dates of the chapters."""

from _f6_00 import FULL, H, draw, figure

EUROPE = [
    (1144, "1144 or 1182", "an early book on alchemy in Latin, translated from the Arabic", 2),
    (1404, "about 1404", "a law of England forbids to multiply gold and silver", 2),
    (1556, "1556", "the book of Georgius Agricola on mines and metals is printed", 1),
    (1576, "1576", "Tycho Brahe gets an island, and builds sixteen furnaces in a cellar", 2),
]
OTHERS = [
    (300, "about 300", "Zosimos writes in Egypt, and he quotes Maria", 2),
    (320, "283 to 343", "Ge Hong, China", 2),
    (815, "about 815", "Jabir ibn Hayyan dies, people tell, and many write under his name", 2),
    (850, "about 850", "Greek books on medicine are translated in Baghdad", 2),
    (950, "about 950", "Geng Xiansheng at a palace in the south of China", 2),
    (987, "987", "Ibn al-Nadim, Baghdad, ends his catalogue of books", 2),
    (1030, "about 1030", "al-Biruni weighs metals in water", 2),
    (1121, "1121", "al-Khazini writes the Book of the Balance of Wisdom", 2),
    (1150, "12th century", "zinc is distilled at Zawar, India", 1),
    (1500, "15th to 17th century", "copper is smelted in decorated pots in the Niari Basin, Congo", 1),
]


@figure("f6-00-long-strip-2", size=(FULL, H), aspect="auto", kind="story",
        alt=("A time line that runs down, from 200 to 1600, with Europe on the left and other places on the right. Left: 1144 or 1182, "
             "about 1404, 1556, 1576. Right: about 300, 283 to 343, about 815, about 850, about 950, 987, about 1030, 1121, 12th "
             "century, 15th to 17th century."))
def strip(c):
    draw(c, 200, 1600, (200, 400, 600, 800, 1000, 1200, 1400, 1600), EUROPE, OTHERS)
