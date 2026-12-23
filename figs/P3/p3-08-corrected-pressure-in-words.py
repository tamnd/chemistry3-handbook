"""P3, Chapter 8, fig:fug-in-words. From measured volumes over phi and the fugacity to the chemical potential, in three steps."""

from _p3_08 import MATTER, WORK, page, rect, tint, words, GIBBS

from chb.figlib import FULL, figure

STEPS = (("1  measure", r"$V_\mathrm{m}$ at each $p$", "with a scale, a tube", "and a gauge", MATTER),
         ("2  take the area", r"$\ln\phi = \int_0^p \frac{1}{p'}\left(\frac{p'V_\mathrm{m}}{RT} - 1\right)\mathrm{d}p'$", r"$f = \phi\, p$", "", WORK),
         ("3  use the old formula", r"$\mu = \mu^\circ + RT \ln\dfrac{f}{p^\circ}$", "with $f$ in the place of $p$", "", GIBBS))


@figure("p3-08-corrected-pressure-in-words", size=(FULL, 1.8), aspect="auto", kind="drawing",
        alt="Three boxes with arrows between them. The first says: measure the molar volume at each pressure. The second: take the area, which gives phi, and f is phi times p. The third: "
            "put f in the place of p in the formula of the chemical potential.")
def steps(c):
    page(c, FULL, 1.8)
    xs = ((0.1, 3.5), (4.3, 9.0), (9.8, 13.35))
    for k, ((x0, x1), (head, first, second, third, col)) in enumerate(zip(xs, STEPS)):
        rect(c, x0, 0.25, x1, 4.2, tint(col, 0.9), col, 1.0)
        m = (x0 + x1) / 2
        words(c, m, 3.75, head, col)
        words(c, m, 2.45, first)
        words(c, m, 1.2 if not third else 1.4, second)
        if third:
            words(c, m, 0.85, third)
        if k:
            c.arrow((xs[k - 1][1] + 0.1, 2.2), (x0 - 0.1, 2.2), color="ink", width=1.4)
