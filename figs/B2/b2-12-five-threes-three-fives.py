"""B2, Chapter 12: how fifteen carbon atoms are dealt anew."""

from _b2_12 import LABEL, LEAF, arrow, beads, page, panel, words

from chb.figlib import FULL, figure

H = 3.0


@figure("b2-12-five-threes-three-fives", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Rows of beads in five columns. Two threes join to a six. The six hands two beads to a three, which gives a four and a five. The four and a three join to a seven. The seven "
            "hands two beads to the last three, which gives two fives. In the end there are three fives.")
def dealing(c):
    page(c, FULL, H)
    s, r = 0.29, 0.12

    def row(x, y, n, colour=None):
        """n beads with the middle of the row at x."""
        if colour:
            panel(c, x - s * (n - 1) / 2 - 0.24, y - 0.24, x + s * (n - 1) / 2 + 0.24, y + 0.24, colour, 0.8)
        beads(c, x - s * (n - 1) / 2, y, n, (), s, r)
        return x + s * (n - 1) / 2 + 0.3, x - s * (n - 1) / 2 - 0.3

    heads = ("five threes", "join", "hand on two", "join", "hand on two")
    xs = (1.1, 3.65, 6.35, 9.25, 12.15)
    for x, t in zip(xs, heads, strict=True):
        words(c, x, 7.15, t, "mutedtext" if t == "five threes" else LABEL)
    a = [row(xs[0], y, 3) for y in (6.2, 5.3, 4.2, 2.9, 1.6)]
    six = row(xs[1], 5.75, 6)
    arrow(c, (a[0][0], 6.2), (six[1], 5.88), "mutedtext", 1.0)
    arrow(c, (a[1][0], 5.3), (six[1], 5.62), "mutedtext", 1.0)
    five1 = row(xs[2], 4.95, 5, LEAF)
    four = row(xs[2], 3.75, 4)
    arrow(c, (six[0], 5.65), (five1[1], 5.05), LABEL, 1.4)
    words(c, 0.5 * (six[0] + five1[1]) + 0.18, 5.72, "2", LABEL)
    arrow(c, (a[2][0], 4.25), (five1[1], 4.8), "mutedtext", 1.0)
    c.path([(six[0] - 0.5, 5.45), (five1[1] - 0.3, 4.15), (four[1], 3.82)], color="mutedtext", width=1.0, arrow="->")
    seven = row(xs[3], 3.35, 7)
    arrow(c, (four[0], 3.7), (seven[1], 3.45), "mutedtext", 1.0)
    arrow(c, (a[3][0], 2.9), (seven[1], 3.22), "mutedtext", 1.0)
    five2 = row(xs[4], 3.9, 5, LEAF)
    five3 = row(xs[4], 2.1, 5, LEAF)
    arrow(c, (seven[0], 3.45), (five2[1], 3.8), "mutedtext", 1.0)
    arrow(c, (seven[0], 3.2), (five3[1], 2.3), LABEL, 1.4)
    words(c, 0.5 * (seven[0] + five3[1]) + 0.22, 2.95, "2", LABEL)
    arrow(c, (a[4][0], 1.6), (five3[1], 2.0), "mutedtext", 1.0)
    words(c, 6.7, 0.6, r"$5\times3 = 15 = 3\times5$")
    c.segment((0.3, 1.05), (13.1, 1.05), color="light", width=0.7)
    words(c, 12.15, 5.5, "three fives", LEAF)
    arrow(c, (12.15, 5.2), (12.15, 4.25), LEAF, 0.8)
    arrow(c, (11.2, 5.45), (five1[0] + 0.05, 5.0), LEAF, 0.8)
