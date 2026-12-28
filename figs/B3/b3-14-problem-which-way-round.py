"""B3, Chapter 14, fig:cpr-problem-which. Three drawings of a guide at the same invented DNA; one is right."""

from _b3 import DNA, GREY, RNA, page, tint
from _b3_01 import panel, words
from _b3_14 import row
from chb.figlib import FULL, figure

UP, LOW = "GACTTAGCAGG", "CTGAATCGTCC"
DRAWN = (("A", "GACUUAGC", "5′", "3′", 1.5), ("B", "CGAUUCAG", "3′", "5′", 1.5), ("C", "CUGAAUCG", "3′", "5′", 2.6))


@figure("b3-14-problem-which-way-round", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="Three panels with the same open DNA. The upper strand is 5 prime GACTTAGCAGG 3 prime, the lower one 3 prime CTGAATCGTCC 5 prime. In A the guide 5 prime GACUUAGC 3 prime lies above the lower strand. In B the guide 3 prime CGAUUCAG 5 prime lies above the lower strand. In C the guide 3 prime CUGAAUCG 5 prime lies below the upper strand.")
def which(c):
    page(c, FULL, 1.75)
    p = 0.3
    for j, (name, guide, left, right, yg) in enumerate(DRAWN):
        x0 = 0.08 + 4.47 * j
        panel(c, x0, 0.1, x0 + 4.34, 4.35, GREY, 0.98)
        words(c, x0 + 0.35, 4.0, name)
        x = x0 + 0.52
        orange = {9: "#FDE7C8", 10: "#FDE7C8"}
        row(c, x, 3.12, UP, p, 0.42, fills=dict.fromkeys(range(11), tint(DNA, 0.9)) | orange, line=DNA)
        row(c, x, 0.98, LOW, p, 0.42, fills=dict.fromkeys(range(11), tint(DNA, 0.9)), line=DNA)
        row(c, x, yg, guide, p, 0.42, fills=dict.fromkeys(range(8), tint(RNA, 0.85)), line=RNA)
        for y, a, b in ((3.12, "5′", "3′"), (0.98, "3′", "5′")):
            words(c, x - 0.07, y, a, "left", gap=1)
            words(c, x + 11 * p + 0.07, y, b, "right", gap=1)
        words(c, x - 0.07, yg, left, "left", RNA, gap=1)
        words(c, x + 8 * p + 0.07, yg, right, "right", RNA, gap=1)
        words(c, x + 5.5 * p, 0.45, "guide on the lower strand" if yg < 2 else "guide on the upper strand", colour=GREY)
