"""Q2, Chapter 6, fig:ens-error-e-is-g. The wrong idea that E is G, for the pair of two water molecules."""

from _q2_06 import FLY, FULL, GREY, HYBRID, SMALL, figure, page, words
from _q2_06_runs import change, pair

H = 2.5
P = change(pair())


@figure("q2-06-error-e-is-g", size=(FULL, H), kind="energy-profile",
        alt="ALT")
def f(c):
    page(c, H)
    k, zero = 0.085, 3.35
    for i, (s, v, color, end) in enumerate(((r"$\Delta E$", P["E"], HYBRID, "bound"), (r"$\Delta G^\circ$", P["G"], FLY, "it falls apart"))):
        x = 1.1 + 6.4 * i
        y = zero + k * v
        c.segment((x, zero), (x + 2.0, zero), width=2.0)
        c.segment((x + 3.3, y), (x + 5.3, y), width=2.0, color=color)
        c.segment((x + 2.0, zero), (x + 3.3, y), width=0.9, dash="dashed", color=GREY)
        words(c, x + 1.0, zero + 0.35, r"2 H$_2$O")
        words(c, x + 4.3, y + 0.35, r"(H$_2$O)$_2$", color=color)
        words(c, x + 4.3, y - 0.38, f"{v:+.1f} kJ/mol".replace("-", "$-$"), color=color)
        words(c, x + 2.65, 5.85, s + ": " + end, color=color)
    words(c, 6.73, 0.4, "298.15 K and 1 bar, B3LYP-D4 and def2-TZVP", size=SMALL, color=GREY)
