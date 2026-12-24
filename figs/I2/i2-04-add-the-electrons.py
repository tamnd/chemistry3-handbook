"""I2, Chapter 4, fig:cfs-add. One, two and three d electrons on the lower shelf with their sums."""

from _i2 import fill, shelves
from _i2_04 import page

from chb.figlib import FULL, figure

IONS = (("Ti^{3+}", 1), ("V^{3+}", 2), ("Cr^{3+}", 3))


@figure("i2-04-add-the-electrons", size=(FULL, 2.15), aspect="auto", kind="energy-profile",
        alt="Three pairs of shelves side by side. Titanium three plus has one electron on the lower shelf, and the sum is minus 0.4 gaps. Vanadium "
            "three plus has two in two orbitals, minus 0.8. Chromium three plus has three in three orbitals, minus 1.2.")
def add_the_electrons(c):
    page(c, FULL, 2.15)
    for k, (ion, n) in enumerate(IONS):
        x = 2.5 + 4.3 * k
        low = fill(n)[0]
        assert sum(len(a) for a in low) == n
        shelves(c, x, 1.85, 2.0, n, names=k == 0, middle=True)
        c.text((x, 5.0), rf"\strut $\mathrm{{{ion}}}$, $\mathrm{{d}}^{n}$", gap=0)
        c.text((x, 0.75), rf"\strut ${n} \times (-0.4) = {-0.4 * n:.1f}$", gap=0)
