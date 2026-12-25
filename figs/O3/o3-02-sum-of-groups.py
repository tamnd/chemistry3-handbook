"""O3, Chapter 2: sum of groups."""

from _o3_02 import bill, CH, CH2, CH3, GAUCHE
from _o3_02_draw import FULL, page, GREY, IN, OUT, words, figure


@figure("o3-02-sum-of-groups", size=(FULL, 2.8), aspect="auto", kind="drawing",
        alt="A bill for 2-methylbutane in kilojoules per mole: three CH3 at minus 42.17 give minus 126.51, one CH2 minus "
            "20.71, one CH minus 7.95, one close pair plus 3.35, sum minus 151.8. On a scale at the right stand the sum with "
            "the pair, minus 151.8, the measured heat, minus 153.7, and the sum without the pair, minus 155.2.")
def sum_of_groups(c):
    page(c, FULL, 2.8)
    c.rounded_rect(0.2, 0.3, 7.9, 6.8, 0.08, fill="white", color=GREY, width=0.8)
    words(c, 0.55, 6.35, "Bill for 2-methylbutane", pos="right")
    words(c, 7.6, 6.35, "kJ/mol", "mutedtext", pos="left")
    c.segment((0.45, 5.95), (7.65, 5.95), color=GREY, width=0.6)
    s = "$-$"
    rows = [("3 × $\\mathrm{CH_3}$, " + s + f"{-CH3:.2f} each", s + f"{-3 * CH3:.2f}"), ("1 × $\\mathrm{CH_2}$", s + f"{-CH2:.2f}"), ("1 × $\\mathrm{CH}$", s + f"{-CH:.2f}"),
            ("1 close pair, a correction", f"+{GAUCHE:.2f}")]
    for k, (a, b) in enumerate(rows):
        y = 5.5 - 0.78 * k
        words(c, 0.55, y, a, "ink" if k < 3 else OUT, pos="right")
        words(c, 7.6, y, b, "ink" if k < 3 else OUT, pos="left")
    c.segment((0.45, 2.7), (7.65, 2.7), color="ink", width=0.9)
    words(c, 0.55, 2.25, "sum", pos="right")
    words(c, 7.6, 2.25, s + f"{-bill('2-methylbutane'):.1f}", pos="left")
    words(c, 0.55, 1.5, "measured", IN, pos="right")
    words(c, 7.6, 1.5, s + "153.7", IN, pos="left")
    words(c, 0.55, 0.75, "sum without the correction", "mutedtext", pos="right")
    words(c, 7.6, 0.75, s + f"{-bill('2-methylbutane', False):.1f}", "mutedtext", pos="left")
    y = lambda e: 0.9 + 0.95 * (e + 156)
    c.segment((9.2, y(-156)), (9.2, y(-150.6)), color="ink", width=0.7)
    for e in range(-156, -150):
        c.tick((9.2, y(e)), (1, 0), length=5)
        words(c, 9.05, y(e), s + f"{-e}", "mutedtext", pos="left")
    for e, t, ink in ((bill("2-methylbutane"), "with the pair", OUT), (-153.7, "measured", IN), (bill("2-methylbutane", False), "without it", "mutedtext")):
        c.segment((9.2, y(e)), (10.4, y(e)), color=ink, width=2.0)
        words(c, 10.6, y(e), t, ink, pos="right")
    words(c, 8.4, 6.5, "kJ/mol", "mutedtext", pos="right")
