"""B1, Chapter 1, fig:cel-square. One square of 50 nm from the inside of the model bacterium: the large molecules, the water, and both.
Places at random with a fixed seed, sizes and numbers to scale."""

from _b1 import STRUT, page
from _b1_01 import SIDE, bar, crowd, square_50

from chb.figlib import FULL, figure

S = 4.2 / SIDE                                        # cm for 1 nm


@figure("b1-01-same-square-three-ways", size=(FULL, 2.2), kind="particles",
        alt="Three squares of 50 nm. Left, 35 round proteins and one ribosome with empty room between them: about a third of the square is covered. Middle, an even field of tiny dots of water. Right, both: proteins and ribosome stand close together and the dots fill every gap.")
def f(c):
    page(c, FULL, 2.2)
    small, big = square_50()
    for k, (words, solid, dots) in enumerate((("only the large molecules", True, False), ("only the water", False, True), ("both", True, True))):
        x = 0.02 + 4.61 * k
        crowd(c, x, 0.7, S, SIDE, small, big, dots=dots, solid=solid)
        c.text((x + 2.1, 5.2), STRUT + words)
    bar(c, 0.02, 0.3, 10 * S, "10 nm")
