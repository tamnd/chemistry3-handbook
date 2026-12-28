"""Q2, Chapter 13, fig:aga-check-agreement. Four sentences for the check."""
from _q2_13 import FULL, HYBRID, card, figure, lines, page, sign, tint

WORDS = (("A", "Fifteen programs solve the same", "equations with nearly the same result."), ("B", "The functional PBE gives the right", "volume for silver."),
         ("C", "In a good program every set", "of potentials is good."), ("D", "Two programs differ by 10 meV for", "a crystal. At least one recipe is poor."))


@figure("q2-13-check-agreement-shows", size=(FULL, 1.9), kind="drawing",
        alt="Four cards. A: fifteen programs solve the same equations with nearly the same result. B: the functional PBE gives the right volume for silver. C: in a good program every set of potentials is good. D: two programs differ by 10 meV for a crystal, and at least one recipe is poor.")
def chart(c):
    page(c, FULL, 1.9)
    for k, (letter, a, b) in enumerate(WORDS):
        x, y = 0.15 + 6.7 * (k % 2), 2.55 - 2.3 * (k // 2)
        card(c, x, y, x + 6.45, y + 2.05, color=HYBRID, fill=tint(HYBRID, 0.94))
        sign(c, x + 0.4, y + 1.65, letter, color=HYBRID)
        lines(c, x + 3.3, y + 1.2, a, b, size="footnotesize")
