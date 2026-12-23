"""P3, Chapter 11, fig:osm-pieces. Six units of sugar, of table salt and of calcium chloride, and the particles they give."""

from _p3_11 import BRINE, SUGAR, beaker, ion, page, places, sugar, words

from chb.figlib import FULL, figure


@figure("p3-11-count-the-pieces", size=(FULL, 2.9), aspect="auto", kind="particles",
        alt="Three beakers. The first has 6 sugar molecules, the second 6 positive and 6 negative ions, the third 6 positive ions with two charges and 12 negative ions. Under them stand the numbers 6, 12 and 18.")
def pieces(c):
    page(c, FULL, 2.9)
    for k, (name, make, n) in enumerate((("sugar", "s", 6), ("table salt", "n", 12), ("calcium chloride", "c", 18))):
        x = 2.4 + 4.35 * k
        y = beaker(c, x, 1.35, 3.7, 4.3, 0.86)
        spots = places(n, (x - 1.5, 1.7, x + 1.5, y - 0.35), 0.66 if n == 18 else 0.8, seed=11 + k)
        for i, (u, v) in enumerate(spots):
            if make == "s":
                sugar(c, u, v, 0.2, 40 * i)
            elif make == "n":
                ion(c, u, v, 0.23, i < 6)
            else:
                ion(c, u, v, 0.25 if i < 6 else 0.23, i < 6, 2 if i < 6 else 1)
        words(c, x, 6.75, f"6 units of {name}" if k < 2 else f"6 units of {name}", SUGAR if make == "s" else BRINE)
        words(c, x, 6.2, (r"$\mathrm{C_{12}H_{22}O_{11}}$", r"$\mathrm{NaCl}$", r"$\mathrm{CaCl_2}$")[k], "mutedtext")
        words(c, x, 0.6, f"{n} particles", "ink", size="normalsize")
