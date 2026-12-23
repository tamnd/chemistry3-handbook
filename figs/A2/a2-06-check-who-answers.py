"""A2, Chapter 6, fig:cnm-check-who. Six nuclei with their spin in units of h/2 pi, as cards."""

from _a2 import GREY, page, tint
from _a2_06 import words

from chb.figlib import FULL, figure

H = 1.05
NUCLEI = (("$^{1}$H", r"$\frac{1}{2}$"), ("$^{2}$H", "$1$"), ("$^{12}$C", "$0$"), ("$^{13}$C", r"$\frac{1}{2}$"), ("$^{14}$N", "$1$"), ("$^{16}$O", "$0$"))


@figure("a2-06-check-who-answers", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Six cards with a nucleus and its spin: hydrogen-1 one half, hydrogen-2 one, carbon-12 zero, carbon-13 one half, nitrogen-14 one, oxygen-16 zero.")
def who(c):
    page(c, FULL, H)
    for k, (name, spin) in enumerate(NUCLEI):
        x = 1.13 + 2.24 * k
        c.rounded_rect(x - 0.95, 0.15, x + 0.95, 2.5, 0.1, color=GREY, width=0.8, fill=tint(GREY, 0.95))
        c.circle((x - 0.35, 1.8), 0.42, color=GREY, fill="white", width=1.0)
        words(c, x - 0.35, 1.8, name)
        words(c, x - 0.8, 0.7, "spin", "mutedtext", pos="right", gap=0)
        c.text((x + 0.45, 0.72), spin, size="normalsize", box=(0.3, 0.6))
