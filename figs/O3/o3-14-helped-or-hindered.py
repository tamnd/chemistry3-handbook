"""O3, Chapter 14: helped or hindered."""

from _o3_14_draw import FULL, page, A, B, GREY, hill, level, OUT, words, figure


@figure("o3-14-helped-or-hindered", size=(FULL, 2.9), aspect="auto", kind="energy-profile",
        alt="Two graphs, each with a level marked normal. Left, model B: the endo pass lies on the normal level and the exo "
            "pass lies below it, with the word helped. Right, the reading of Brown: the exo pass lies on the normal level and "
            "the endo pass lies above it, with the word hindered. The gap is the same in both.")
def helped_or_hindered(c):
    page(c, FULL, 2.9)
    gap = 1.7
    for k, (say, normal, ink) in enumerate((("Winstein: the bridge helps", 1, B), ("Brown: the wing is in the way", 0, A))):
        x = 0.4 + 6.8 * k
        lo = 3.6 - (gap if normal else 0) + 0.6
        words(c, x + 2.9, 6.95, say, ink)
        c.segment((x + 0.2, 4.2), (x + 5.9, 4.2), color=GREY, width=0.9, dash="dotted")
        words(c, x + 5.95, 4.45, "normal", GREY, "left")
        hill(c, x + 0.9, x + 4.9, 1.0, lo, 1.6, OUT, 1.9)
        hill(c, x + 0.9, x + 4.9, 1.0, lo + gap, 1.6, GREY, 1.9, "dashed")
        level(c, x, x + 0.9, 1.0, "", "")
        level(c, x + 4.9, x + 5.8, 1.6, "", "")
        words(c, x + 2.9, lo + gap + 0.3, r"\textit{endo}", GREY)
        words(c, x + 2.9, lo - 0.75, r"\textit{exo}", OUT)
        if normal:
            c.arrow((x + 2.9, 4.1), (x + 2.9, lo + 0.1), color=ink, width=1.4)
            words(c, x + 4.25, 3.2, "helped", ink, "right")
        else:
            c.arrow((x + 2.9, 4.3), (x + 2.9, lo + gap - 0.1), color=ink, width=1.4)
            words(c, x + 4.0, 5.3, "hindered", ink, "right")
    words(c, 0.4, 0.35, "The gap between the two passes is the same on both sides.", "mutedtext", "right")
