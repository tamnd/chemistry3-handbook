"""B3, Chapter 14, fig:cpr-three-views. One cut for the eye, as a molecule and on paper. The number is 6.11e9 places over 4^22 texts."""

from _b3 import DNA, GREY, RNA, WRONG, page, tint
from _b3_01 import lines, panel, words
from _b3_14 import cas9, cut
from chb.figlib import FULL, figure

if f"{2 * 3.055e9 / 4**22:.5f}" != "0.00035":
    raise ValueError("the number of places by chance is not the one in the picture")


@figure("b3-14-three-views-cas9", size=(FULL, 2.6), aspect="auto", kind="three-views",
        alt="Three panels. For the eye: a gel with one band on the left and two lower bands on the right, after the cut. The molecules: a protein of two halves holds a double strand; inside it a pink guide lies along one strand, and both strands have a red cut near the right end. On paper: 6.1 thousand million places in our genome, times one in four to the power 22, gives 0.00035 places by chance.")
def three_views(c):
    page(c, FULL, 2.6)
    for a, b, title in ((0.1, 3.3, "for the eye"), (3.5, 9.3, "the molecules"), (9.5, 13.3, "on paper")):
        panel(c, a, 0.1, b, 6.5, GREY, 0.96)
        words(c, (a + b) / 2, 6.15, title)
    c.polygon([(0.45, 1.35), (2.95, 1.35), (2.95, 5.6), (0.45, 5.6)], fill="#1E293B", color="#0F172A", width=1.0)
    for x in (1.1, 2.3):
        c.polygon([(x - 0.36, 5.25), (x + 0.36, 5.25), (x + 0.36, 5.42), (x - 0.36, 5.42)], fill="#475569", color=None)
    for x, y in ((1.1, 4.45), (2.3, 3.4), (2.3, 2.2)):
        c.polygon([(x - 0.36, y - 0.08), (x + 0.36, y - 0.08), (x + 0.36, y + 0.08), (x - 0.36, y + 0.08)], fill="#FDBA74", color=None)
    words(c, 1.1, 0.95, "before")
    words(c, 2.3, 0.95, "after")
    words(c, 1.7, 0.45, "one band, two bands")
    x, y = 6.4, 3.3
    cas9(c, x, y, 0.98, apart=1.05)
    a, b, z = 5.0, 7.35, 0.26
    for u, v in ((3.7, a - 0.35), (b + 0.35, 9.1)):
        n = round((v - u) / 0.2)
        for k in range(n):
            w = u + (k + 0.5) * (v - u) / n
            c.segment((w, y - z), (w, y + z), color=tint(DNA, 0.45), width=1.0)
    for k in range(11):
        w = a + 0.1 + k * (b - a - 0.2) / 10
        c.segment((w, y - z - 0.2), (w, y + 0.08), color=tint(RNA, 0.4), width=1.0)
    c.path([(3.7, y + z), (a - 0.35, y + z), (a, y + z + 0.45), (b, y + z + 0.45), (b + 0.35, y + z), (9.1, y + z)], color=DNA, width=1.9)
    c.path([(3.7, y - z), (a - 0.35, y - z), (a, y - z - 0.2), (b, y - z - 0.2), (b + 0.35, y - z), (9.1, y - z)], color=DNA, width=1.9)
    c.path([(a, y + 0.08), (b, y + 0.08), (b + 0.05, y + 0.02)], color=RNA, width=2.4)
    cut(c, 6.95, y + z + 0.45, 0.16)
    cut(c, 6.95, y - z - 0.2, 0.16)
    words(c, 4.75, 5.55, "guide of RNA", colour=RNA)
    c.segment((4.9, 5.3), (5.35, y + 0.18), color=RNA, width=0.7)
    words(c, 8.45, 1.0, "two cuts", colour=WRONG)
    c.segment((8.2, 1.25), (7.08, y - z - 0.35), color=WRONG, width=0.7)
    words(c, 4.25, 1.0, "protein")
    c.segment((4.55, 1.22), (5.2, 1.85), color=GREY, width=0.7)
    words(c, 6.4, 0.45, "nothing in it can write")
    lines(c, 11.4, 5.35, ["places in our genome", r"$6.1\times10^{9}$"], line=0.55)
    lines(c, 11.4, 3.95, ["22 letters fit by chance", r"$1/4^{22}=5.7\times10^{-14}$"], line=0.55)
    c.segment((9.9, 2.75), (12.9, 2.75), color=GREY, width=0.8)
    lines(c, 11.4, 2.3, ["places by chance", "0.00035"], line=0.55)
    words(c, 11.4, 0.45, "is that sure enough?")
