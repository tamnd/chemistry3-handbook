"""P6, Chapter 3, fig:prt-few-are-enough. A thousand molecules of oxygen at 363 K, two of them shaking. Their places are random."""

from _p6_03 import ENERGY, FULL, GREY, MARK, exp, page, random, tint, words

from chb.figlib import figure


@figure("p6-03-how-few-are-enough", size=(FULL, 2.7), kind="drawing",
        alt="A thousand small grey dots in twenty rows of fifty. Two of them are larger and red, with a ring. They "
            "are the two molecules that shake.")
def f(c):
    page(c, FULL, 2.7)
    a = exp(-2239 / 363.15)
    assert round(1000 * a / (1 + a)) == 2
    chosen = random.Random(3).sample(range(1000), 2)
    for i in range(1000):
        row, col = divmod(i, 50)
        p = (0.65 + 0.248 * col, 1.45 + 0.255 * row)
        if i in chosen:
            c.circle(p, 0.2, color=ENERGY, width=1.0, layer=MARK)
            c.circle(p, 0.1, color=ENERGY, width=0.4, fill=ENERGY, layer=MARK)
        else:
            c.circle(p, 0.065, color=None, width=0.2, fill=tint(GREY, 0.45), layer=MARK)
    words(c, 6.7, 0.6, "a thousand molecules at 363 K; two carry all the energy of shaking")
