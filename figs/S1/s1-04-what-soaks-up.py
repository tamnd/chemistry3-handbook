"""S1, Chapter 4, fig:wet-what-soaks-up. Two things that must soak up water, and two that must keep it out."""

from _s1 import card, page, thing

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-04-what-soaks-up", size=(FULL, 1.75), kind="drawing",
        alt="Four cards: a sponge with holes, a green rubber boot, a violet towel on a rail, and a red umbrella of plastic.")
def what_soaks_up(c):
    page(c, FULL, 1.75)
    for k, (n, m) in enumerate((("sponge", "sponge"), ("boot", "rubber"), ("towel", "cloth"), ("umbrella", "plastic"))):
        x = 0.1 + 3.36 * k
        thing(card(c, x, 0.05, x + 3.2, 4.4, n, fill="#FFF6E3"), n, m)
