"""Q1, Chapter 6, fig:spi-problem-second-zero. States 1 and 3, equal spins, the first electron at 0.3 of the box."""

from _q1_06 import MOST, SQUARE, base, density, frame, held, page, second

from chb.figlib import figure

H, FIRST = 2.5, 0.3
G = second(-1, FIRST, 1, 3)
assert G(FIRST) < 1e-20 and G(1 - FIRST) < 1e-20 and min(G(0.2), G(0.5), G(0.8)) > 0.05


@figure("q1-06-problem-second-zero", size=(MOST, H), kind="graph",
        alt="A box with one curve. The first electron is at 0.3 of the length. The curve is zero there and once more in the right half, with a high hill in the middle and lower hills at the two sides.")
def zero(c):
    page(c, MOST, H)
    top = max(G(i / 400) for i in range(401))
    f = frame(c, (0, 1), (0, 1.15 * top), (0.9, 1.35, 11.4, 5.55))
    base(c, f, (0, 0.5, 1), up="chance for each length")
    density(c, f, G, SQUARE, width=2.2, fill=True)
    held(c, f, FIRST, 1.02 * top, "the first one")
