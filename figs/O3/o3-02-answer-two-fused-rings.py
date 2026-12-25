"""O3, Chapter 2: answer two fused rings."""

from _o3_02 import fused, strain
from _o3_02_draw import FULL, page, axes, bar, GREY, lines, SMALL_RING, tint, words, figure


@figure("o3-02-answer-two-fused-rings", size=(FULL, 2.95), aspect="auto", kind="graph",
        alt="Pairs of bars, strain of the molecule beside the sum of its two single rings, in kilojoules per mole. Rings of "
            "three and four: 236.0 beside 224.8. Three and five: 137.7 beside 142.5. Three and six: 121.5 beside 116.5, with "
            "a dashed mark at 130.5. Three and three with one corner: 265.9 beside 230.8.")
def answer_two_fused_rings(c):
    page(c, FULL, 2.95)
    at = axes(c, (1.5, 12.9, 1.95, 6.3), (0, 4), (0, 300), [], [0, 100, 200, 300], "", "strain, kJ/mol")
    S = {n: strain(n) for n in (3, 4, 5, 6)}
    for k, (n, other, rows) in enumerate((("bicyclo[2.1.0]pentane", 4, ["bicyclo-", "[2.1.0]pentane", "3 and 4"]), ("bicyclo[3.1.0]hexane", 5, ["bicyclo-", "[3.1.0]hexane", "3 and 5"]),
                                           ("bicyclo[4.1.0]heptane", 6, ["bicyclo-", "[4.1.0]heptane", "3 and 6"]), ("spiropentane", 3, ["spiropentane", "3 and 3,", "one corner"]))):
        s, t = fused(n), S[3] + S[other]
        a, b, d = (at(k + u, 0)[0] for u in (0.14, 0.5, 0.86))
        y0 = at(0, 0)[1]
        bar(c, a, b, y0, at(0, s)[1], SMALL_RING, f"{s:.1f}" if other != 6 else "")
        bar(c, b, d, y0, at(0, t)[1], GREY, f"{t:.1f}")
        if other == 6:
            c.segment((a, at(0, s + 9)[1]), (b, at(0, s + 9)[1]), color=SMALL_RING, width=1.3, dash="dashed")
            words(c, (a + b) / 2, at(0, s + 9)[1] + 0.24, "130.5")
            words(c, (a + b) / 2, at(0, s)[1] - 0.26, "121.5")
        lines(c, (a + d) / 2, 1.22, rows, leading=0.42)
    for x, ink, name in ((1.8, SMALL_RING, "measured strain"), (6.2, GREY, "sum of the two single rings")):
        c.rounded_rect(x, 0.16, x + 0.36, 0.42, 0.04, fill=tint(ink, 0.45), color=ink, width=0.8)
        words(c, x + 0.5, 0.29, name, "mutedtext", pos="right")
