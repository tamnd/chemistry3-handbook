"""P3, Chapter 11, fig:osm-check-which-way. Three tubes A, B and C with two liquids each."""

from _p3_11 import BRINE, POOL, SALT_WATER, SUGAR, SWEET, WATER, page, tube, words

from chb.figlib import FULL, figure


@figure("p3-11-check-which-way", size=(FULL, 2.5), aspect="auto", kind="apparatus",
        alt="Three U-tubes with a wall at the lowest place and equal levels. A: water on the left, sugar 0.1 on the right. B: sugar 0.2 on the left, water on the right. C: table salt 0.1 on the left, sugar 0.2 on the right.")
def which(c):
    page(c, FULL, 2.5)
    kinds = {"water": (POOL, WATER, ""), "sugar": (SWEET, SUGAR, "sugar"), "salt": (SALT_WATER, BRINE, "table salt")}
    for k, (name, a, na, b, nb) in enumerate((("A", "water", "", "sugar", "0.1"), ("B", "sugar", "0.2", "water", ""), ("C", "salt", "0.1", "sugar", "0.2"))):
        x = 2.3 + 4.43 * k
        tube(c, x, 1.55, 1.0, 2.4, 2.4, 3.5, half=1.0, bore=0.75, fills=(kinds[a][0], kinds[b][0]), colours=(kinds[a][1], kinds[b][1]))
        words(c, x, 5.75, name, size="normalsize")
        for d, s, n in ((-1, a, na), (1, b, nb)):
            words(c, x + 1.05 * d, 1.0, kinds[s][2] or "water", kinds[s][1])
            if n:
                words(c, x + 1.05 * d, 0.52, n + " mol/L", kinds[s][1], size="footnotesize")
