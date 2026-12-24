"""P6, Chapter 5, fig:stp-check-stairs. Check question: five cards and three empty stairs."""

from _p6_05 import FULL, GREY, SMALL, STORE, TEX, card, page, words

from chb.figlib import figure

CARDS = (("He", "300 K"), ("HI", "300 K"), ("H2", "40 K"), ("N2", "3000 K"), ("Cl2", "1000 K"))


@figure("p6-05-check-order-five-gases", size=(FULL, 2.7), kind="drawing",
        alt="Three empty stairs with the heights 1.5, 2.5 and 3.5 R. Over them five cards: helium at 300 kelvin, hydrogen iodide "
            "at 300, hydrogen at 40, nitrogen at 3000 and chlorine at 1000 kelvin.")
def f(c):
    page(c, FULL, 2.7)
    for i, (g, t) in enumerate(CARDS):
        x = 0.55 + 2.55 * i
        card(c, x, 5.35, x + 2.15, 6.45, [TEX[g], t], color=STORE)
    y0, k = 0.4, 1.05
    xs = (1.4, 5.1, 8.8, 12.5)
    pts = [(xs[0], y0)]
    for i in range(3):
        top = y0 + k * (1.5 + i)
        pts += [(xs[i], top), (xs[i + 1], top)]
        words(c, (xs[i] + xs[i + 1]) / 2, top - 0.4, (r"$\frac32R$", r"$\frac52R$", r"$\frac72R$")[i])
        c.segment((xs[i], y0), (xs[i], top), color=GREY, width=0.4)
    c.path([*pts, (xs[3], y0)], width=1.6)
    c.segment((xs[0] - 0.4, y0), (xs[3] + 0.4, y0), width=1.0)
    words(c, 0.75, 1.7, "$C_V$", size=SMALL, color=GREY)
