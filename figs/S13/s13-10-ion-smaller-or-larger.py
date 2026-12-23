"""S13, Chapter 10, fig:tre-ion-smaller-or-larger. Shell models of Na and Na⁺, Cl and Cl⁻."""

from _s13 import page
from _s13_10 import CLOUD, core, counts, ring

from chb.figlib import FULL, figure, tint

assert counts(10) == [2, 8] and counts(18) == [2, 8, 8]


@figure("s13-10-ion-smaller-or-larger", size=(FULL, 1.95), kind="particles",
        alt="Four shell models. Sodium with 11 plus and the shells 2, 8, 1 loses its one outer electron: the ion has only the shells 2 and 8 and is smaller. Chlorine with 17 plus and the "
            "shells 2, 8, 7 takes up one electron: the ion has 2, 8, 8 and is a little larger, because eight outer electrons push each other more than seven.")
def ions(c):
    page(c, FULL, 1.95)
    y = 2.9
    sets = ((1.75, "Na", 11, 11, (0.5, 0.92, 1.5)), (4.75, "Na^{+}", 11, 10, (0.46, 0.84)),
            (8.05, "Cl", 17, 17, (0.42, 0.78, 1.25)), (11.75, "Cl^{-}", 17, 18, (0.42, 0.78, 1.42)))
    for x, s, z, e, radii in sets:
        c.circle((x, y), radii[-1] + 0.02, fill=tint(CLOUD, 0.75), color="none", width=0)
        for r, n in zip(radii, counts(e), strict=True):
            ring(c, x, y, r, n, size=0.085)
        core(c, x, y, z, 0.31)
        c.label((x, 0.95), rf"\mathrm{{{s}}}", pos="center")
        c.text((x, 0.4), ", ".join(map(str, counts(e))), pos="center", size="footnotesize")
    c.arrow((3.45, y), (3.75, y), width=1.2)
    c.arrow((9.55, y), (10.1, y), width=1.2)
