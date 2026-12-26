"""F7, Chapter 7, fig:apt-only-itself. How often the first row is in a product of two rows of the octahedron."""

from _f7_07 import DARK, GROUP, HEAD, RIGHT, ROWS, page, row, square

from chb.figlib import WIDE, figure


@figure("f7-07-first-row-only-with-itself", size=(WIDE, 3.2), kind="drawing",
        alt="A square of ten times ten boxes for the ten rows of the octahedron. The ten boxes on the diagonal are green and have a 1. The ninety other boxes have a 0.")
def itself(c):
    page(c, WIDE, 3.2)
    names, s = list(ROWS["Oh"]), 0.7
    x, y = 2.6, 7.3
    ones = 0
    for i, a in enumerate(names):
        c.label((x - 0.45, y - (i + 0.5) * s), row(a), pos="center", size="small")
        c.label((x + (i + 0.5) * s, y + 0.35), row(a), pos="center", size="small")
        for j, b in enumerate(names):
            n = sum(k * p * q for (k, _), p, q in zip(HEAD["Oh"], ROWS["Oh"][a], ROWS["Oh"][b], strict=True)) / len(GROUP["Oh"])
            assert n == (a == b)
            ones += int(n)
            square(c, (x + j * s, y - (i + 1) * s), (x + (j + 1) * s, y - i * s), color="light", fill=RIGHT if n else "white", width=0.6)
            c.text((x + (j + 0.5) * s, y - (i + 0.5) * s), str(int(n)), size="small", color="white" if n else "mutedtext")
    square(c, (x, y - 10 * s), (x + 10 * s, y), color=DARK, width=1.1)
    assert ones == 10
