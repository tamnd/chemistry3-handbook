"""O3, Chapter 2: check the bill."""

from _o3_02 import CH, CH3, GAUCHE
from _o3_02_draw import FULL, page, GREY, IN, words, figure


@figure("o3-02-check-the-bill", size=(FULL, 2.45), aspect="auto", kind="drawing",
        alt="A sheet of paper with a bill for 2,3-dimethylbutane in kilojoules per mole. Four CH3 at minus 42.17 give minus "
            "168.7. One CH gives minus 7.9. Two close pairs give plus 6.7. The sum is minus 169.9, and the measured heat is "
            "minus 177.8.")
def check_the_bill(c):
    page(c, FULL, 2.45)
    xy = {1: (1.0, 2.35), 2: (2.05, 2.95), 3: (3.1, 2.35), 4: (4.15, 2.95), 5: (2.05, 4.15), 6: (3.1, 1.15)}
    for a, b in ((1, 2), (2, 3), (3, 4), (2, 5), (3, 6)):
        c.segment(xy[a], xy[b], color="ink", width=1.6)
    words(c, 2.6, 0.55, "2,3-dimethylbutane")
    c.rounded_rect(5.6, 0.3, 12.9, 5.95, 0.08, fill="white", color=GREY, width=0.8)
    words(c, 5.95, 5.5, "Bill for 2,3-dimethylbutane", pos="right")
    words(c, 12.6, 5.5, "kJ/mol", "mutedtext", pos="left")
    c.segment((5.85, 5.1), (12.65, 5.1), color=GREY, width=0.6)
    s = "$-$"
    rows = [("4 × $\\mathrm{CH_3}$, " + s + "42.17 each", s + f"{-4 * CH3:.1f}"), ("1 × $\\mathrm{CH}$, " + s + "7.95 each", s + f"{-CH:.1f}"), ("2 close pairs, +3.35 each", f"+{2 * GAUCHE:.1f}")]
    for k, (a, b) in enumerate(rows):
        words(c, 5.95, 4.65 - 0.75 * k, a, pos="right")
        words(c, 12.6, 4.65 - 0.75 * k, b, pos="left")
    c.segment((5.85, 2.7), (12.65, 2.7), color="ink", width=0.9)
    words(c, 5.95, 2.2, "sum", pos="right")
    words(c, 12.6, 2.2, s + "169.9", pos="left")
    words(c, 5.95, 1.35, "measured", IN, pos="right")
    words(c, 12.6, 1.35, s + "177.8", IN, pos="left")
