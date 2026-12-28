"""B3, Chapter 14, fig:cpr-two-letters. Three meetings of the protein and the DNA: no GG, GG with a wrong text, GG with the right one (Sternberg 2014)."""

from _b3 import DNA, GREY, RIGHT, page
from _b3_01 import lines, panel, words
from _b3_14 import RNA, cas9, field, ladder
from chb.figlib import FULL, figure, tint

ORANGE = "#B45309"


@figure("b3-14-two-letters-first", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="Three panels. In the first the protein floats above a closed double strand without the letters GG and leaves at once. In the second it sits on the letters GG and has opened a few pairs beside them, but the text is wrong, and it leaves. In the third it sits on GG, all pairs are open, and the guide lies along one strand.")
def two_letters(c):
    page(c, FULL, 2.3)
    heads = (("no GG", ["touches and leaves,", "the helix stays shut"]), ("GG, but another text", ["opens a little,", "shuts again, leaves"]), ("GG and the right text", ["opens all twenty", "and stays"]))
    for k, (head, foot) in enumerate(heads):
        x0 = 0.1 + 4.5 * k
        panel(c, x0, 0.1, x0 + 4.35, 5.75, GREY if k < 2 else RIGHT, 0.97)
        mid, y = x0 + 2.18, 2.9
        words(c, mid, 5.4, head)
        lines(c, mid, 0.95, foot)
        if k == 0:
            cas9(c, mid - 0.2, 4.15, 0.42)
            c.path([(mid - 0.95, 4.35), (mid - 0.85, 3.85), (mid - 0.5, y + 0.42)], color=None)
            c.arrow((mid + 1.0, y + 0.45), (mid + 1.55, 4.75), color=GREY, width=1.1)
            ladder(c, x0 + 0.25, x0 + 4.1, y)
            field(c, mid + 0.45, mid + 0.95, y, 0.62, "white", GREY)
            words(c, mid + 0.7, y, "CA")
            continue
        cas9(c, mid - 0.05, y, 0.72, apart=1.1)
        g0 = mid + 0.62
        a = g0 - (0.5 if k == 1 else 1.75)
        ladder(c, x0 + 0.25, a - 0.15, y)
        ladder(c, g0, x0 + 4.1, y)
        c.path([(a - 0.15, y + 0.25), (a, y + 0.42), (g0 - 0.12, y + 0.42), (g0, y + 0.25)], color=DNA, width=1.6)
        c.path([(a - 0.15, y - 0.25), (a, y - 0.36), (g0 - 0.12, y - 0.36), (g0, y - 0.25)], color=DNA, width=1.6)
        n = 2 if k == 1 else 8
        for j in range(n):
            u = a + 0.08 + (g0 - 0.2 - a) * j / (n - 1)
            c.segment((u, y - 0.36), (u, y + 0.06), color=tint(RNA, 0.4), width=1.0)
        c.path([(a, y + 0.06), (g0 - 0.08, y + 0.06)] if k == 2 else [(g0 - 1.5, y + 0.78), (a - 0.3, y + 0.62), (a, y + 0.06), (g0 - 0.08, y + 0.06)], color=RNA, width=2.2)
        field(c, g0 + 0.02, g0 + 0.58, y, 0.62, "#FDE7C8", ORANGE)
        words(c, g0 + 0.3, y, "GG")
        if k == 1:
            c.arrow((x0 + 3.6, y + 0.6), (x0 + 4.05, 4.75), color=GREY, width=1.1)
