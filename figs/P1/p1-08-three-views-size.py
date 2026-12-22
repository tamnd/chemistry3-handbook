"""P1, Chapter 8, fig:pul-three-views-size. One mole of sodium and one of potassium, in three views."""

from _p1_08 import CLOUD, METAL, slater

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch

NA_CUBE = (22.990 / 0.97) ** (1 / 3)    # cm: the edge of a cube of one mole; densities 0.97 and 0.89 g/cm3 from PubChem
K_CUBE = (39.098 / 0.89) ** (1 / 3)
assert round(NA_CUBE, 1) == 2.9 and round(K_CUBE, 1) == 3.5
assert round(slater(11)[2], 1) == round(slater(19)[2], 1) == 2.2


def cube(c, x, y, a, fill):
    d = 0.38 * a
    c.polygon([(x, y), (x + a, y), (x + a, y + a), (x, y + a)], fill=tint(fill, 0.55), width=0.8)
    c.polygon([(x, y + a), (x + a, y + a), (x + a + d, y + a + d), (x + d, y + a + d)], fill=tint(fill, 0.75), width=0.8)
    c.polygon([(x + a, y), (x + a + d, y + d), (x + a + d, y + a + d), (x + a, y + a)], fill=tint(fill, 0.35), width=0.8)


@figure("p1-08-three-views-size", size=(FULL, 2.6), panels=3, kind="three-views",
        alt="Sodium and potassium in three views. What you see: a cube of 23 grams of sodium with an edge of 2.9 "
            "centimetres, and under it a larger cube of 39 grams of potassium with an edge of 3.5 centimetres. What the "
            "particles do: small sodium atoms and larger potassium atoms side by side, to the same scale. What the "
            "symbols say: the outer electron is 3s1 with about 2.2 protons left, and 4s1 with about 2.2 protons left.")
def three_views_size(see, do, symbols):
    ch.three_views(see, do, symbols, height=10.4)
    k = 0.85
    cube(see, 0.9, 6.1, k * NA_CUBE, CLOUD)
    cube(see, 0.9, 0.9, k * K_CUBE, CLOUD)
    for y, words in ((8.6, ("sodium", "23 g", "24 cm³")), (3.5, ("potassium", "39 g", "44 cm³"))):
        for i, word in enumerate(words):
            see.text((5.55, y - 0.95 * i), word, pos="right")
    for y0, name, rows in ((9.6, "Na", 2), (4.6, "K", 2)):
        r = METAL[name] / 200
        for j in range(rows):
            for i in range(4 if name == "Na" else 3):
                x, y = (5 - r * (3.5 if name == "Na" else 2.5)) + r * (2 * i + j % 2), y0 - r - j * r * 3**0.5
                do.circle((x, y), r, fill=tint(CLOUD, 0.55), color="ink", width=0.6)
                do.circle((x, y), 0.07, fill="ink", color="none", width=0)
    for y, s, n in ((7.6, "Na", 3), (2.5, "K", 4)):
        symbols.label((5, y + 0.75), rf"\mathrm{{{s}}}{{:}}\ {n}\mathrm{{s}}^1", pos="center")
        symbols.label((5, y - 0.45), rf"n = {n},\quad Z_\mathrm{{eff}} \approx 2.2", pos="center")
    symbols.segment((1.5, 5.1), (8.5, 5.1), color="muted", width=0.5)
