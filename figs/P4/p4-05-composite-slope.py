"""P4, Chapter 5, fig:war-composite. Constants multiply along the top row, and the slopes add along the bottom row."""

from _p4_05 import FULL, LINE, READY, USED, card, page, text, tint

from chb.figlib import figure

H = 2.3


@figure("p4-05-composite-slope", size=(FULL, H), kind="drawing",
        alt="Two rows. Top: the measured constant k is the root of K, times k2, divided by k3. Bottom, under each of them its share of the slope: the activation energy is one half of the "
            "heat, plus E2, minus E3.")
def composite(c):
    page(c, FULL, H)
    xs = (2.0, 5.3, 8.6, 11.9)
    top = (r"$k$", r"$K^{1/2}$", r"$k_2$", r"$k_3$")
    low = (r"$E_\mathrm{a}$", r"$\frac{1}{2}\,\Delta H^\circ$", r"$E_2$", r"$E_3$")
    foot = ("measured", "a balance", "a step", "a step")
    for x, a, b, w, col in zip(xs, top, low, foot, (LINE, READY, USED, USED), strict=True):
        text(c, x, 5.45, w, "muted", size="footnotesize")
        card(c, x - 1.05, 3.85, x + 1.05, 5.1, color=col, fill=tint(col, 0.88))
        text(c, x, 4.47, a, col)
        card(c, x - 1.05, 0.75, x + 1.05, 2.0, color=col, fill="white")
        text(c, x, 1.37, b, col)
        c.arrow((x, 3.7), (x, 2.15), color="muted")
    for x, a, b in ((3.65, "$=$", "$=$"), (6.95, r"$\times$", "$+$"), (10.25, r"$\div$", "$-$")):
        text(c, x, 4.47, a, size="large")
        text(c, x, 1.37, b, size="large")
    text(c, 6.95, 3.17, "constants multiply,", "muted", size="footnotesize")
    text(c, 6.95, 2.7, "slopes add", "muted", size="footnotesize")
    text(c, 6.95, 0.3, "a constant under the line counts with a minus sign", "muted", size="footnotesize")
