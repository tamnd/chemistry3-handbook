"""F7, Chapter 7, fig:apt-two-red. The fifteen drawings of an octahedron with two red and four blue corners, in two heaps."""

from _f7_07 import DARK, PAPER, heaps, octahedron, page, square

from chb.figlib import FULL, figure


@figure("f7-07-two-red-balls", size=(FULL, 2.9), kind="drawing",
        alt="Fifteen small octahedra. In a frame at the left are three that have their two red corners opposite each other: up and down, left and right, front and back. In a second frame are the twelve others, whose red corners are neighbours.")
def fifteen(c):
    page(c, FULL, 2.9)
    opposite, side = sorted(heaps("RRBBBB"), key=len)
    assert (len(opposite), len(side)) == (3, 12)
    for a, b, word in ((0.1, 2.75, "3 drawings"), (3.0, 13.35, "12 drawings")):
        square(c, (a, 0.7), (b, 7.25), color=DARK, fill=PAPER, width=1.0)
        c.text(((a + b) / 2, 0.32), word, size="small")
    for heap, x0, cols in ((opposite, 1.42, 1), (side, 4.32, 4)):
        for k, word in enumerate(heap):
            at = (x0 + 2.57 * (k % cols), 6.15 - 2.15 * (k // cols))
            octahedron(c, (16, 14, 0.82, at), word, r=0.17, width=0.9)
