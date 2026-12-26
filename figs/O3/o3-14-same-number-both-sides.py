"""O3, Chapter 14: same number both sides."""

from _o3_14_draw import FULL, page, GREY, hill, level, OUT, rise, words, figure


@figure("o3-14-same-number-both-sides", size=(FULL, 2.9), aspect="auto", kind="energy-profile",
        alt="In the middle a valley with the ion. To the left and to the right two ways lead to esters. The endo pass lies "
            "18.4 kJ/mol above the exo pass. Arrows to the ion say the way in, arrows from it say the way out.")
def same_number_both_sides(c):
    page(c, FULL, 2.9)
    x0, x1, x2 = 1.3, 6.7, 12.1
    lo, hi = 3.6, 5.7
    hill(c, 1.9, 6.0, 1.7, lo, 2.5, OUT, 1.9)
    hill(c, 7.4, 11.5, 2.5, hi, 2.2, GREY, 1.9, "dashed")
    level(c, 0.8, 1.9, 1.7, "", r"\textit{exo} ester", OUT)
    level(c, 11.5, 12.6, 2.2, "", r"\textit{endo} ester", GREY)
    level(c, 6.0, 7.4, 2.5, "", "ion")
    c.segment((3.95, lo), (7.2, lo), color=GREY, width=0.8, dash="dotted")
    c.segment((6.2, hi), (9.4, hi), color=GREY, width=0.8, dash="dotted")
    rise(c, 6.7, lo, hi, "18.4 kJ/mol", side="left")
    words(c, 3.95, lo + 0.3, r"\textit{exo} pass", OUT)
    words(c, 9.45, hi + 0.3, r"\textit{endo} pass", GREY)
    c.arrow((2.6, 1.0), (5.4, 1.0), color="ink", width=1.0)
    words(c, 4.0, 0.7, "in: fast")
    c.arrow((5.4, 0.35), (2.6, 0.35), color="ink", width=1.0)
    words(c, 4.0, 0.08, "out: common")
    c.arrow((10.8, 1.0), (8.0, 1.0), color="ink", width=1.0)
    words(c, 9.4, 0.7, "in: slow")
    c.arrow((8.0, 0.35), (10.8, 0.35), color="ink", width=1.0)
    words(c, 9.4, 0.08, "out: rare")
