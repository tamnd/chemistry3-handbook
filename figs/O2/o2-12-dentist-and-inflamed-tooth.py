"""O2, Chapter 12, fig:amn-dentist. The same number of molecules beside a nerve at two pH, with the free ones of lidocaine (7.9)."""

from _o2_12 import FILL, FLESH, PAIR, RIGHT, base, free, lines, page, panel, tint, words

from chb.figlib import FULL, figure

H = 2.75
N = 25


def tissue(c, x, y, count, colour):
    """25 molecules in five rows, the free ones in the top row beside the nerve."""
    for k in range(N):
        i, j = k % 5, k // 5
        base(c, x + 1.02 * i, y - 0.58 * j, k >= count, 0.17)
        if k < count and j == 0:
            c.path([(x + 1.02 * i, y + 0.4), (x + 1.02 * i, y + 1.0)], color=PAIR, width=1.5, arrow="->")


@figure("o2-12-dentist-and-inflamed-tooth", size=(FULL, H), aspect="auto", kind="particles",
        alt="Two panels with a nerve on top and 25 molecules of an amine under it. Left, healthy tissue at pH 7.4: six are free, and arrows lead them into the nerve. Right, inflamed tissue at pH 6.4: one is "
            "free, and one arrow leads into the nerve. All the others carry a proton.")
def dentist(c):
    page(c, FULL, H)
    for x0, ph, name, colour in ((0.1, 7.4, "healthy", RIGHT), (6.88, 6.4, "inflamed", FLESH)):
        n = round(N * float(free(7.9, ph)))
        assert n == (6 if ph == 7.4 else 1)
        panel(c, x0, 0.9, x0 + 6.48, 6.05, colour, 0.94)
        c.polygon([(x0 + 0.05, 4.75), (x0 + 6.43, 4.75), (x0 + 6.43, 5.75), (x0 + 0.05, 5.75)], color=None, fill=tint("#A16207", 0.72), layer=FILL)
        for y in (4.75, 5.75):
            c.path([(x0 + 0.05, y), (x0 + 6.43, y)], color="#A16207", width=1.6)
        words(c, x0 + 0.2, 5.55, "nerve", "#713F12", pos="right")
        tissue(c, x0 + 1.2, 3.65, n, colour)
        words(c, x0 + 3.24, 6.5, f"{name}, pH {ph}", colour)
        k = 5 if n > 1 else 1
        for i in range(k):
            base(c, x0 + 1.2 + 1.02 * i, 4.99, True, 0.17)
        lines(c, x0 + 3.24, 0.45, (f"{n} of {N} are free",), PAIR)
