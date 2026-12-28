"""T4, Chapter 8: a bay dries out in five pictures"""

from _t4_08 import arrow, GREY, GYPSUM_INK, page, POTASH_INK, ROCK_INK, SALT_INK, says, tint, water, words

from chb.figlib import FULL, figure

H = 2.5


@figure("t4-08-old-sea", size=(FULL, H), aspect="auto", kind="story",
        alt="Five basins side by side with less and less water. In the first one only water with the sun above. In the second a thin grey layer of gypsum on the floor. In the third a thick white layer of table salt on it. In the fourth a violet layer of potassium salts on top and only a puddle of water. In the fifth no water, and clay covers all layers.")
def f(c):
    page(c, FULL, H)
    heads = ("1", "2", "3", "4", "5")
    below = (["a full", "bay"], ["gypsum", "falls"], ["table salt", "falls"], ["potash falls", "in the last puddle"], ["clay comes", "on top"])
    layers = ((), ((0.18, GYPSUM_INK, 0.45),), ((0.18, GYPSUM_INK, 0.45), (0.95, GREY, 0.97)), ((0.18, GYPSUM_INK, 0.45), (1.25, GREY, 0.97), (0.24, POTASH_INK, 0.35)), ((0.18, GYPSUM_INK, 0.45), (1.25, GREY, 0.97), (0.24, POTASH_INK, 0.35), (0.75, ROCK_INK, 0.55)))
    level = (2.4, 2.05, 1.7, 1.85, 0)
    for k in range(5):
        x, y = 0.3 + 2.62 * k, 1.75
        c.path([(x, y + 2.6), (x, y), (x + 2.3, y), (x + 2.3, y + 2.6)], color="ink", width=1.3)
        for high, ink, t in layers[k]:
            c.polygon([(x, y), (x + 2.3, y), (x + 2.3, y + high), (x, y + high)], fill=tint(ink, t), color=ink, width=0.6)
            y += high
        if level[k]:
            water(c, x, y, x + 2.3, 1.75 + level[k], SALT_INK, 0.72)
        words(c, x + 1.15, 1.05, below[k])
        if k < 4:
            c.circle((x + 1.15, 5.55), 0.24, fill="#F6C344", color="#B7791F", width=0.8)
            for i in (-1, 0, 1):
                arrow(c, [(x + 1.15 + 0.55 * i, 4.25), (x + 1.15 + 0.55 * i, 4.95)], colour=SALT_INK, width=0.8)
    words(c, 11.93, 5.35, "the sea is gone", colour=GREY)
    says(c, 13.3, 0.35, "drawn, not to scale")
