"""O3, Chapter 14: factor of 350."""

from _o3_14 import climb
from _o3_14_draw import FULL, page, GREY, hill, level, OUT, rise, words, figure


@figure("o3-14-factor-of-350", size=(FULL, 2.7), aspect="auto", kind="energy-profile",
        alt="Two ways from one level at the left. The pass of the endo ester is higher than the pass of the exo ester by 14.5 "
            "kJ/mol. Behind both passes stands the same ion.")
def factor_of_350(c):
    page(c, FULL, 2.7)
    lo, d = 3.4, climb(350) / 7.0
    hill(c, 1.6, 8.6, 1.0, lo, 2.2, OUT, 1.9)
    hill(c, 1.6, 8.6, 1.0, lo + d, 2.2, GREY, 1.9, "dashed")
    level(c, 0.5, 1.6, 1.0, "", "ester")
    level(c, 8.6, 9.7, 2.2, "", "ion")
    for y in (lo, lo + d):
        c.segment((5.1, y), (10.7, y), color="muted", width=0.7, dash="dotted")
    rise(c, 10.4, lo, lo + d, "14.5 kJ/mol", side="right")
    words(c, 5.1, lo - 0.95, r"\textit{exo}, 350 times as fast", OUT)
    words(c, 5.1, lo + d + 0.3, r"\textit{endo}", GREY)
    c.arrow((0.2, 0.9), (0.2, 6.1), color="ink", width=0.8)
    words(c, 0.4, 6.2, "energy", pos="right")
    words(c, 13.2, 0.35, "both climbs are drawn too short", "mutedtext", "left")
