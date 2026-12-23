"""Q1, Chapter 6, fig:spi-sign-makes-a-hole. The second electron of a pair in a flat box, when the first one was found at a quarter."""

from _q1_06 import GREY, MOST, SQUARE, base, density, frame, held, page, second, text

from chb.figlib import figure

H, FIRST = 2.75, 0.25
MINUS_KIND, PLUS_KIND, NAMES = (second(k, FIRST) for k in (-1, 1, 0))
assert MINUS_KIND(FIRST) < 1e-20 < 1 < PLUS_KIND(FIRST)


@figure("q1-06-sign-makes-a-hole", size=(MOST, H), kind="graph",
        alt="A box with three curves for the second electron. The first electron was found at a quarter of the length. The full curve is zero there and has its high hill at about 0.7. "
            "The broken curve is highest near the first electron. The dotted curve has two equal hills.")
def hole(c):
    page(c, MOST, H)
    f = frame(c, (0, 1), (0, 3.7), (0.9, 1.2, 11.4, 6.1))
    base(c, f, (0, 0.5, 1), up="chance for each length")
    held(c, f, FIRST, 3.4, "the first one was found here", "right")
    density(c, f, NAMES, GREY, "dotted", 1.4)
    density(c, f, PLUS_KIND, SQUARE, "dashed", 1.6)
    density(c, f, MINUS_KIND, SQUARE, "solid", 2.2)
    text(c, *f(0.40, 2.55), "plus kind", SQUARE, "right", gap=2)
    text(c, *f(0.79, 2.45), "minus kind", SQUARE, "right", gap=2)
    text(c, *f(0.75, 0.9), "with names", GREY)
