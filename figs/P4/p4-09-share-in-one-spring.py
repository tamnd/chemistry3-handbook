"""P4, Chapter 9, fig:alo-share-in-one-spring. The share of the good ways against the number of springs."""

from _p4_09 import COOL, FORMED, FULL, INK, SMALL, frame, math, page, powers, share, text

from chb.figlib import figure

H = 2.7
assert [round(share(10, 5, s), 3) for s in (2, 3, 5, 10)] == [0.545, 0.318, 0.126, 0.022]
assert [round(share(6, 5, s), 3) for s in (2, 3, 5, 10)] == [0.286, 0.107, 0.024, 0.002]


@figure("p4-09-share-in-one-spring", size=(FULL, H), kind="graph",
        alt="The share of the good ways on powers of ten against the number of springs, 1 to 12. Two rows of dots begin at one. For ten portions they fall slowly to one in a hundred. For six portions they fall faster, "
            "to one in a thousand.")
def shares(c):
    page(c, FULL, H)
    f = frame(c, (0, 12), (-3.4, 0.15), (1.6, 0.95, 9.8, 6.0))
    yt, yl = powers(-3, 0)
    f.axes("s", "P", "", "", xticks=(0, 2, 4, 6, 8, 10, 12), yticks=yt, yticklabels=yl, over=0.3)
    for m, col, words in ((10, FORMED, "ten portions"), (6, COOL, "six portions")):
        ys = [math.log10(share(m, 5, s)) for s in range(1, 13)]
        c.path([f(s, y) for s, y in zip(range(1, 13), ys, strict=True)], color=col, width=0.8)
        for s, y in enumerate(ys, 1):
            c.circle(f(s, y), 0.08, n=30, color=col, fill=col)
        text(c, *f(12, ys[-1]), words, col, "right", gap=5, size=SMALL)
    text(c, *f(4.6, -0.35), "five are needed in one spring", INK, "right", gap=0, size=SMALL)
