"""P6, Chapter 3, fig:prt-ladder-by-halving. The endless sum on a strip of the length two."""

from _p6_03 import FACTOR, FILL, FULL, SMALL, page, rect, words

from chb.figlib import figure


@figure("p6-03-ladder-by-halving", size=(FULL, 1.9), kind="drawing",
        alt="A strip of the length two. The first piece fills one half of it, the next a quarter, then an eighth, "
            "a sixteenth and so on. Each piece takes half of the gap that is left. Under the strip a scale from 0 "
            "to 2.")
def f(c):
    page(c, FULL, 1.9)
    x0, scale, x = 0.9, 5.8, 0.0
    names = ("1", "$\\tfrac12$", "$\\tfrac14$", "$\\tfrac18$", "$\\tfrac1{16}$")
    for i in range(10):
        a = 0.5**i
        rect(c, x0 + x * scale, 1.75, x0 + (x + a) * scale, 3.15, color=FACTOR, fill=FACTOR, k=0.6 + 0.22 * (i % 2), width=0.7,
             layer=FILL)
        if i < 4:
            words(c, x0 + (x + a / 2) * scale, 2.45, names[i])
        x += a
    assert 2 - x == 0.5**9
    rect(c, x0, 1.75, x0 + 2 * scale, 3.15, width=1.2)
    c.arrow((x0 + 1.9375 * scale - 0.18, 3.8), (x0 + 1.9 * scale + 0.02, 3.2), width=0.8)
    words(c, x0 + 1.9 * scale - 0.1, 4.1, names[4])
    c.segment((x0, 1.35), (x0 + 2 * scale, 1.35), width=0.9)
    for t, s in ((0, "0"), (1, "1"), (1.5, "1.5"), (1.75, "1.75"), (2, "2")):
        c.segment((x0 + t * scale, 1.25), (x0 + t * scale, 1.45), width=0.9)
        words(c, x0 + t * scale, 0.9, s, size=SMALL)
    words(c, x0 + scale, 0.35, "sum so far")
