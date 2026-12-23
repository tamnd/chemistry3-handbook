"""P3, Chapter 10, fig:mix-summary-mixing. The chapter on one page as a map of ideas."""

from _p3 import GIBBS, page
from _p3_10 import FIRST, HENRY, SECOND
from _p3_ideas import box, link

from chb.figlib import FULL, figure

H = 3.6


@figure("p3-10-summary-mixing", size=(FULL, H), kind="map",
        alt="A map with arrows. From the pressure of one substance over a mixture an arrow goes to its chemical potential. Two lines stand beside it, Raoult's for the solvent "
            "and Henry's for a rare solute. From the chemical potential an arrow goes to the activity, x times gamma. From the activities of both an arrow goes to the "
            "Gibbs energy of mixing, and from there two arrows: one valley, one liquid; two valleys, two layers.")
def summary(c):
    page(c, FULL, H)
    p = box(c, 2.6, 7.9, 4.2, 1.3, ("the pressure of B", "over the mixture, $p_{\\mathrm{B}}$"), FIRST, strong=True)
    m = box(c, 10.6, 7.9, 4.6, 1.3, ("the push of B in the liquid", r"$\mu_{\mathrm{B}} = \mu_{\mathrm{B}}^* + RT\ln(p_{\mathrm{B}}/p_{\mathrm{B}}^*)$"), GIBBS, strong=True)
    a = box(c, 10.6, 5.25, 4.6, 1.3, ("activity, from one zero", r"$a_{\mathrm{B}} = \gamma_{\mathrm{B}}x_{\mathrm{B}}$"), SECOND, strong=True)
    r = box(c, 2.6, 5.6, 4.2, 0.95, (r"solvent: $\gamma \to 1$, $p = xp^*$",), "#374151")
    h = box(c, 2.6, 4.2, 4.2, 0.95, (r"rare solute: $p = xK_{\mathrm{H}}$",), HENRY)
    g = box(c, 6.73, 2.35, 7.4, 1.0, (r"$\Delta_{\mathrm{mix}}G_{\mathrm{m}} = RT\,(x_{\mathrm{A}}\ln a_{\mathrm{A}} + x_{\mathrm{B}}\ln a_{\mathrm{B}})$",), GIBBS, strong=True)
    one = box(c, 3.3, 0.6, 5.0, 0.85, "one valley: one liquid")
    two = box(c, 10.15, 0.6, 5.0, 0.85, "two valleys: two layers")
    link(c, p, m, "equal at rest")
    link(c, m, a, "choose a zero", side=1)
    link(c, r, a)
    link(c, h, a)
    link(c, a, g, "add both", side=1)
    link(c, g, one)
    link(c, g, two)
