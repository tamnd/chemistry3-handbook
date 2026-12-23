"""S1, Front matter, fig:s1-kit. The things for the labs; the three that most homes do not have carry a basket."""

from _s1 import bowl, jug, lens, sieve, thing
from _s1_00 import Art, grid, shopping
from _s1_04 import cup
from _s1_07 import magnet
from _s1_08 import sponge
from _s1_09 import heap, tray

from chb.figlib import FULL, figure

COLOURS = "real"
WORDS = ("bowl", "jug", "sieve", "cups", "spoon", "towel", "sponge", "magnet", "lens", "sand")


@figure("s1-00-kit", size=(FULL, 2.7), kind="drawing",
        alt="Ten cards with a word on each: a clear bowl, a jug with water, a blue plastic sieve, three clear cups, a wooden spoon, a towel, a yellow sponge, a dark grey magnet, "
            "a large hand lens and a heap of sand on a tray. The last three cards are yellow and have a small shopping basket in the corner.")
def kit(c):
    for k, ((x0, y0, x1, y1), a) in enumerate(grid(c, 10, 5, 2.7, words=WORDS, fills=["#FFFFFF"] * 7 + ["#FFF1C9"] * 3)):
        x, w = (x0 + x1) / 2, WORDS[k]
        if w == "bowl":
            bowl(a.sub((0, 0.6), 0.95), 0.0)
        elif w == "jug":
            jug(a.sub((0, 0.3), 0.9))
        elif w == "sieve":
            sieve(a.sub((-0.4, 0.4), 0.95))
        elif w == "cups":
            for dx in (-0.72, 0, 0.72):
                cup(c, x + dx, y0 + 1.2, 0.42, water=False)
        elif w == "spoon":
            thing(a.sub((-0.95, 0.35), 1.0, turn=-52), "spoon", "wood")
        elif w == "towel":
            thing(a.sub((0, 0.0), 1.0), "towel", "cloth")
        elif w == "sponge":
            sponge(a.sub((0, 0.6), 0.95))
        elif w == "magnet":
            magnet(a.sub((-0.2, 0.9), 0.95))
        elif w == "lens":
            Art(c).dot((x - 0.4, y0 + 2.1), 0.55, "#EAF4FB")
            lens(c, (x - 0.4, y0 + 2.1), 0.55)
        else:
            tray(a.sub((-0.1, 0.7), 1.25))
            heap(a.sub((-0.1, 0.65)), "sand", 0.85)
        if k > 6:
            shopping(Art(c, (x1 - 0.45, y1 - 0.75), 0.55))
