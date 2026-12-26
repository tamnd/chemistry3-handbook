"""F7, Chapter 11, fig:oct-error-gap. The table allows a small gap, a large gap and the reversed order."""

from _f7_11 import MIRROR, TURN, hook, page, shelf, small_row, square

from chb.figlib import FULL, figure


@figure("f7-11-error-symmetry-gives-delta", size=(FULL, 2.4), kind="drawing",
        alt="At the left a box says that five d orbitals are eg plus t2g. Three arrows go to three level drawings. In the first one the pair eg lies a little above the set t2g, in the second one it lies far above it, and in the third one it lies below it. All three have a hook.")
def gaps(c):
    page(c, FULL, 2.4)
    square(c, (0.2, 2.35), (3.4, 3.9), color="#475569", fill="white", width=1.1)
    c.text((1.8, 3.5), "five d orbitals", size="small")
    c.label((1.8, 2.8), small_row("Eg") + " + " + small_row("T2g"), pos="center")
    for k, (low, high) in enumerate(((2.75, 3.6), (1.9, 5.0), (3.8, 2.5))):
        x = 4.9 + 3.0 * k
        shelf(c, x, low, 1.4, small_row("T2g"), many=3, gap=0.1, color=TURN)
        shelf(c, x + 0.24, high, 0.92, many=2, gap=0.12, color=MIRROR)
        c.label((x + 1.5, high), small_row("Eg"), pos="right", gap=0, size="small", color=MIRROR)
        hook(c, (x + 0.7, 0.7))
    c.arrow((3.55, 3.12), (4.5, 3.12), color="muted", width=1.4)
