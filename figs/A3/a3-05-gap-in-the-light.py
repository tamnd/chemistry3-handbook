"""A3, Chapter 5, fig:glw-gap. A thousand points and 998 points in even rows."""

from _a3_05 import DISTURB, FILL, FULL, IN, page, words

from chb.figlib import figure


@figure("a3-05-gap-in-the-light", size=(FULL, 2.3), kind="particles",
        alt="Two blocks of small violet points in even rows, 40 in a row and 25 rows. The left block has all 1,000 points. In "
            "the right block two points are missing, one in the upper left part and one in the lower right part; an orange "
            "ring is around each gap.")
def fig(c):
    page(c, FULL, 2.3)
    missing = {(9, 17), (28, 6)}
    for x0, gone in ((0.5, set()), (7.25, missing)):
        k = 0
        for i in range(40):
            for j in range(25):
                if (i, j) not in gone:
                    c.circle((x0 + 0.147 * i, 1.05 + 0.147 * j), 0.045, n=8, color=None, fill=IN, layer=FILL)
                    k += 1
        assert k == 1000 - len(gone)
    for i, j in missing:
        c.circle((7.25 + 0.147 * i, 1.05 + 0.147 * j), 0.17, n=30, color=DISTURB, width=1.2)
    words(c, 3.37, 0.5, "before the cup: 1,000")
    words(c, 10.1, 0.5, "behind the cup: 998")
    words(c, 6.73, 5.2, "a model of an absorbance of 0.001", color="mutedtext")
