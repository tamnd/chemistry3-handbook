"""P4, Chapter 5, fig:war-check-digits. Four ways to print the fit of the five constants of 1921."""

from _p4_05 import FULL, N2O5, card, math, page, text

from chb.figlib import figure

H = 1.9
assert f"{math.exp(N2O5.fit.intercept) / 1e13:.1f}" == "4.8" and f"{N2O5.fit.intercept:.2f} {N2O5.fit.intercept_err:.2f} {N2O5.e:.2f} {N2O5.ue:.2f}" == "31.51 0.39 103.59 1.04"
CARDS = ((r"$A = 4.8372 \times 10^{13}\ \mathrm{s}^{-1}$",),
         (r"$A = 5 \times 10^{13}\ \mathrm{s}^{-1}$", r"$E_\mathrm{a} = 104$ kJ/mol"),
         (r"$\ln (A\,\mathrm{s}) = 31.5 \pm 0.4$", r"$E_\mathrm{a} = 103.6 \pm 1.0$ kJ/mol"),
         (r"$\ln (A\,\mathrm{s}) = 31.51 \pm 0.39$, tie $-0.999$", r"$E_\mathrm{a} = 103.59 \pm 1.04$ kJ/mol"))


@figure("p4-05-check-digits-of-a", size=(FULL, H), kind="drawing",
        alt="Four cards. Card 1: A with five digits and nothing else. Card 2: A and the activation energy with one and three digits. Card 3: ln A and the activation energy, each "
            "with its uncertainty. Card 4: the same with one more digit, and the tie of minus 0.999.")
def cards(c):
    page(c, FULL, H)
    for i, words in enumerate(CARDS):
        x, y = 0.1 + 6.7 * (i % 2), 2.5 - 2.4 * (i // 2)
        card(c, x, y, x + 6.5, y + 2.2, fill="white")
        text(c, x + 0.35, y + 1.8, str(i + 1), "muted")
        for j, w in enumerate(words):
            text(c, x + 3.25, y + (1.1 if len(words) == 1 else 1.42 - 0.75 * j), w)
