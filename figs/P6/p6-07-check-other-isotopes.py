"""P6, Chapter 7, fig:keq-others. Three pairs of nuclei that change partners."""

from _p6_07 import FULL, GREY, MANY, MARK, SMALL, WAY, page, tint, words

from chb.figlib import figure

ROWS = ((1, 2, r"$^1$H$_2$ + $^2$H$_2$", "H"), (14, 15, r"$^{14}$N$_2$ + $^{15}$N$_2$", "N"), (35, 37, r"$^{35}$Cl$_2$ + $^{37}$Cl$_2$", "Cl"))


@figure("p6-07-check-other-isotopes", size=(FULL, 2.6), kind="drawing",
        alt="Three rows. In each, two pairs of equal balls become two pairs of unequal balls. The volume of a ball follows its mass: 1 and 2 for "
            "hydrogen, 14 and 15 for nitrogen, 35 and 37 for chlorine. Only for hydrogen can you see the difference.")
def f(c):
    page(c, FULL, 2.6)
    for i, (m, n, name, _) in enumerate(ROWS):
        y = (5.7, 4.05, 1.85)[i]
        r1, r2 = 0.165 * m ** (1 / 3), 0.165 * n ** (1 / 3)
        words(c, 0.2, y, name, pos="right")
        for x, a, b in ((4.35, 0, 0), (6.65, 1, 1), (10.0, 0, 1), (12.3, 0, 1)):
            ra, rb = (r1, r2)[a], (r1, r2)[b]
            for px, r, k, mass in ((x - 0.85 * ra, ra, a, (m, n)[a]), (x + 0.85 * rb, rb, b, (m, n)[b])):
                color = MANY if k else WAY
                c.circle((px, y), r, color=color, width=0.9, fill=tint(color, 0.62 if k else 0.93), layer=MARK)
                words(c, px, y, str(mass), color=color, size=SMALL)
        c.arrow((7.9, y + 0.08), (8.7, y + 0.08), width=1.0)
        c.arrow((8.7, y - 0.08), (7.9, y - 0.08), width=1.0)
    words(c, 6.7, 0.3, "the volume of a ball follows the mass of the nucleus", size=SMALL, color=GREY)
