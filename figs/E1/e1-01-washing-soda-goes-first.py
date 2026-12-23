"""E1, Chapter 1, fig:soa-washing-soda. Carbonate ions take the calcium out of hard water before the soap comes."""

from _e1 import PLAIN, ion, page, surfactant, water
from _e1_01 import STRUT

from chb.figlib import FULL, figure

CALCIUM, CARBONATE = r"\mathrm{Ca^{2+}}", r"\mathrm{CO_3^{2-}}"
N = 4


@figure("e1-01-washing-soda-goes-first", size=(FULL, 2.15), kind="particles",
        alt="Three pictures of water. Left: four purple calcium ions and four teal carbonate ions, apart. Middle: the four calcium ions and the four "
            "carbonate ions sit together as a small solid on the ground. Right: the same solid, and above it soap ions that are free, some of them at the "
            "surface with their tails in the air.")
def washing_soda_goes_first(c):
    page(c, FULL, 2.15)
    r = 0.37
    for k, words in enumerate(("carbonate comes", "chalk falls out", "the soap stays free")):
        x = 2.13 + 4.6 * k
        water(c, x - 2.05, 0.8, x + 2.05, 4.45)
        if k == 0:
            free = [(-1.45, 3.75), (0.45, 3.05), (-0.6, 1.6), (1.5, 1.5)], [(-0.45, 3.6), (1.45, 3.8), (-1.5, 2.3), (0.5, 1.85)]
        else:
            block = [(-1.14 + 0.76 * j, 1.2 + 0.76 * i, (i + j) % 2) for i in range(2) for j in range(4)]
            free = [(u, v) for u, v, s in block if s], [(u, v) for u, v, s in block if not s]
        assert len(free[0]) == len(free[1]) == N
        for places, symbol, colour in zip(free, (CALCIUM, CARBONATE), (None, PLAIN), strict=True):
            for u, v in places:
                ion(c, (x + u, v), symbol, r, **({"colour": colour} if colour else {}))
        if k == 2:
            for j in range(6):
                surfactant(c, (x - 1.6 + 0.64 * j, 4.36), 90, length=0.6, r=0.14, bend=12 * (-1) ** j)
            for u, v, a in ((-1.55, 2.65, 15), (0.05, 3.3, 195), (0.7, 2.7, 20), (1.7, 3.55, 200)):
                surfactant(c, (x + u, v), a, length=0.65, r=0.14, bend=20)
        c.text((x, 0.35), STRUT + words)
