"""I2, Chapter 3, fig:cis-tree. The six forms of a complex with two A, two B and two C as a tree of questions."""

from _i2_03 import ACROSS, forms, mini, page, tint

from chb.figlib import FULL, figure

ENDS = ("AABCBC", "AABBCC", "BBAACC", "CCAABB", "ABABCC", "ABACCB")
SIZE = (6, 12, 12, 12, 24, 24)


def across(places):
    return {places[i] for i, j in ACROSS.items() if places[i] == places[j]}


@figure("i2-03-count-in-a-tree", size=(FULL, 3.2), aspect="auto", kind="drawing",
        alt="A tree. The first question is whether the two A are across from each other. If yes, the next question is whether the two B are across, and there "
            "are two ends. If no, the tree asks the same for the B and then for the C, and there are four ends. The last two ends are mirror images. "
            "Under the ends stand 6, 12, 12, 12, 24 and 24 drawings.")
def count_in_a_tree(c):
    page(c, FULL, 3.2)
    assert [across(e) for e in ENDS] == [{"A", "B", "C"}, {"A"}, {"B"}, {"C"}, set(), set()]
    assert sorted(SIZE) == sorted(n for _, n, _ in forms("MA2B2C2", "octahedron")[0]) and sum(SIZE) == 90
    xs = [1.2 + 2.21 * k for k in range(6)]

    def ask(x, y, words):
        c.rounded_rect(x - 1.25, y - 0.3, x + 1.25, y + 0.3, 0.12, fill=tint("#0F766E", 0.88), color="accent", width=1.0)
        c.text((x, y), r"\strut " + words, gap=0)

    def branch(x0, y0, x1, y1, word):
        c.path([(x0, y0), (x1, y0), (x1, y1)], color="mutedtext", width=1.2)
        c.text((x1 + (0.12 if x1 > x0 else -0.12), y1 + 0.32), r"\strut " + word, pos="right" if x1 > x0 else "left", gap=0, color="mutedtext")

    left, right, low = (xs[0] + xs[1]) / 2, 7.85, 10.05
    branch(5.1 - 1.25, 7.65, left, 6.25, "yes")
    branch(5.1 + 1.25, 7.65, right, 6.25, "no")
    ask(5.1, 7.65, "two A across?")
    branch(left - 0.0, 5.65, xs[0], 3.6, "yes")
    branch(left + 0.0, 5.65, xs[1], 3.6, "no")
    ask(left, 5.95, "two B across?")
    branch(right - 1.25, 5.95, xs[2], 3.6, "yes")
    branch(right + 1.25, 5.95, low, 5.05, "no")
    ask(right, 5.95, "two B across?")
    branch(low - 1.25, 4.75, xs[3], 3.6, "yes")
    c.path([(low, 4.45), (low, 4.05)], color="mutedtext", width=1.2)
    c.path([(xs[4], 3.6), (xs[4], 4.05), (xs[5], 4.05), (xs[5], 3.6)], color="mutedtext", width=1.2)
    c.text((low + 0.15, 4.25), r"\strut no", pos="right", gap=0, color="mutedtext")
    ask(low, 4.75, "two C across?")
    for x, places, n in zip(xs, ENDS, SIZE, strict=True):
        mini(c, x, 2.45, places, s=0.82, r=0.21, words=True)
        c.text((x, 0.85), rf"\strut {n} drawings", gap=0)
    c.segment(((xs[4] + xs[5]) / 2, 1.3), ((xs[4] + xs[5]) / 2, 3.55), color="mutedtext", width=1.0, dash="dashed")
    c.text(((xs[4] + xs[5]) / 2, 0.3), r"\strut mirror images", gap=0, color="mutedtext")
