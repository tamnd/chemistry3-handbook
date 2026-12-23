"""Q1, Chapter 6, fig:spi-error-hole-from-charge. The charge is switched off: the wrong idea expects a flat curve, the calculation keeps the hole."""

from _q1_06 import INK, MOST, SQUARE, base, cross, density, frame, held, page, second, text

from chb.figlib import figure

H, FIRST = 2.35, 0.3


@figure("q1-06-error-hole-from-charge", size=(MOST, H), kind="graph",
        alt="Two boxes with the first electron at 0.3 of the length. Left, crossed out, a flat curve for the second electron. Right the computed curve for equal spins. It is zero at the first electron and high in the other half.")
def hole(c):
    page(c, MOST, H)
    for i, title in enumerate(("no charge, so no hole?", "no charge, and still a hole")):
        x = 0.6 + 6.1 * i
        f = frame(c, (0, 1), (0, 3.3), (x, 1.05, x + 4.9, 4.5))
        base(c, f, (0, FIRST, 1), words="second electron")
        if i:
            density(c, f, second(-1, FIRST), SQUARE, width=2.2, fill=True)
        else:
            c.segment(f(0, 1), f(1, 1), color=SQUARE, width=2.0)
            cross(c, *f(0.12, 0.25), *f(0.88, 2.9))
        held(c, f, FIRST, 3.1)
        text(c, *f(0.5, 3.4), title, INK, "above", gap=5, size="small")
