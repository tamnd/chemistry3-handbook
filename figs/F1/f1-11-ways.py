"""F1, Chapter 11, fig:cha-ways. The sixteen ways to fill four places, sorted by the mass of the molecule."""

from itertools import product

from _f1_11 import HEAVY, LIGHT, ways

from chb.figlib import BACK, FULL, MARK, figure

PLACES = ((0, 0.36), (0.36, 0), (0, -0.36), (-0.36, 0))


@figure("f1-11-ways", size=(FULL, 3.4), kind="particles",
        alt="Sixteen small molecules in five columns. Each has a carbon atom in the middle and four bromine atoms around it. The "
            "columns belong to the masses 328, 330, 332, 334 and 336 and have 1, 4, 6, 4 and 1 molecules. The molecules of a column "
            "have 0, 1, 2, 3 and 4 heavy bromine atoms, each time at other places.")
def sorted_ways(c):
    for k in range(5):
        kind = [e for e in product((1, 0), repeat=4) if sum(e) == k]
        assert len(kind) == ways(4, k)
        x = 2.75 * k
        for row, places in enumerate(kind):
            y = 1.3 * row
            for (u, v), heavy in zip(PLACES, places, strict=True):
                c.segment((x, y), (x + u, y + v), color="ink", width=1.0, layer=BACK)
                c.circle((x + u, y + v), 0.175, fill=HEAVY if heavy else LIGHT, color="white", width=0.5)
            c.circle((x, y), 0.1, fill="#404040", color="none", width=0, layer=MARK)
        c.segment((x - 1.0, -0.8), (x + 1.0, -0.8), color="muted", width=0.8)
        c.text((x, -1.15), str(328 + 2 * k), pos="center")
        c.text((x, -1.75), f"{len(kind)} of 16", pos="center", size="footnotesize")
    c.text((-1.2, -1.15), "mass", pos="left", gap=0)
    for y, color, words in ((6.6, LIGHT, r"$^{79}\mathrm{Br}$"), (5.9, HEAVY, r"$^{81}\mathrm{Br}$")):
        c.circle((-0.4, y), 0.21, fill=color, color="white", width=0.5)
        c.text((-0.05, y), words, pos="right", gap=0)
