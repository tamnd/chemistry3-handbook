"""P3, Chapter 8, fig:fug-steps. Two ways from T, p and the shares to phi: B of the pairs, or an equation of state."""

from _p3_08 import GREY, MATTER, WORK, page, words
from _p3_ideas import box, link

from chb.figlib import FULL, figure


@figure("p3-08-steps-of-a-calculation", size=(FULL, 3.4), aspect="auto", kind="drawing",
        alt="A chart with two ways down. From T, p and the shares the left way goes over B of each pair to ln phi from B, for low pressure. The right way goes over a and b of each gas and over the mixed "
            "a and b to the volume and ln phi from the equation. Both end at f = phi x p and at the chemical potential.")
def ways(c):
    page(c, FULL, 3.4)
    top = box(c, 6.73, 7.9, 5.0, 0.85, "$T$, $p$ and the shares $x_i$", GREY, True)
    l1 = box(c, 3.0, 6.1, 5.0, 0.85, "$B_{ij}$ of each pair", MATTER)
    l2 = box(c, 3.0, 3.1, 5.0, 1.25, ["mix $B$, and then", r"$\ln\phi_i = \frac{p}{RT}\,(2\sum_j x_jB_{ij} - B)$"], MATTER, line=0.52)
    r1 = box(c, 10.4, 6.1, 5.4, 0.85, "$a_i$ and $b_i$ from the critical point", WORK)
    r2 = box(c, 10.4, 4.6, 5.4, 0.85, "mix $a$ and $b$", WORK)
    r3 = box(c, 10.4, 3.1, 5.4, 1.25, [r"$pV_\mathrm{m}/(RT)$ from the equation,", r"then $\ln\phi_i$"], WORK, line=0.52)
    end = box(c, 6.73, 1.0, 7.4, 0.95, r"$f_i = \phi_i\,x_i\,p$, and $\mu_i = \mu_i^\circ + RT\ln(f_i/p^\circ)$", GREY, True)
    for a, b in ((top, l1), (top, r1), (l1, l2), (r1, r2), (r2, r3), (l2, end), (r3, end)):
        link(c, a, b)
    words(c, 1.75, 7.35, "low pressure", MATTER)
    words(c, 11.7, 7.35, "any pressure", WORK)
