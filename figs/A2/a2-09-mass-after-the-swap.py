"""A2, Chapter 9, fig:exh-mass. The molecular ions of three phenols before and after a bath in heavy water."""

from _a2_09 import FULL, GREY, MASS, STRUT, Sheet, figure, page

H, D = 1.00783, 2.01410
SETS = (("phenol", "one OH", 1, 94, 91.5), ("benzene-1,2-diol", "two OH", 2, 110, 107.8), ("benzene-1,2,3-triol", "three OH", 3, 126, 124.2))
assert all(94 + 16 * (n - 1) == m and round(n * (D - H)) == n for _, _, n, m, _ in SETS)


@figure("a2-09-mass-after-the-swap", size=(FULL, 2.4), aspect="auto", kind="spectrum",
        alt="Three small mass spectra. Phenol goes from 94 to 95, benzene-1,2-diol from 110 to 112, and benzene-1,2,3-triol from 126 to 129. The bar before "
            "the bath is grey and dashed, and the bar after it is brown. An arrow between them says plus 1, plus 2 and plus 3.")
def masses(c):
    page(c, FULL, 2.4)
    for k, (name, count, n, m, left) in enumerate(SETS):
        x0 = 0.25 + 4.5 * k
        s = Sheet(c, (x0, x0 + 3.95, 1.15, 4.5), left, left + 7, "mass", (m, m + n), "$m/z$", mark=False)
        s.bar(m, 0.72, colour=GREY, width=2.4, dash="dashed")
        s.bar(m + n, 0.72, colour=MASS, width=3.2)
        c.arrow((s.x(m), s.y(0.8)), (s.x(m + n), s.y(0.8)), color=MASS, width=1.3)
        c.text((s.x(m + n / 2), s.y(0.8) + 0.3), STRUT + f"$+{n}$", color=MASS)
        c.text((x0 + 1.97, 5.6), STRUT + name)
        c.text((x0 + 1.97, 5.12), STRUT + count, color="mutedtext")
