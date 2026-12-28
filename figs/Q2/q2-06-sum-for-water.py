"""Q2, Chapter 6, fig:ens-water-sum. The sum of the worked example for steam, line by line."""

from _q2_06 import FLY, FULL, GREY, SHAKE, SMALL, TURN, figure, num, page, table, words

H = 2.3
S = (num.flight(18.0106), num.turn((27.877, 14.512, 9.285), 2), sum(num.shake(w) for w in (3657, 1595, 3756)))
assert [f"{v:.2f}" for v in S] == ["144.91", "43.77", "0.03"] and f"{sum(S):.1f}" == "188.7", S


@figure("q2-06-sum-for-water", size=(FULL, H), kind="drawing",
        alt="A table with four lines. Flight: from the mass 18.0106 u, 144.91. Turn: from the constants 27.877, 14.512 and 9.285 per centimetre and s = 2, 43.77. Shaking: from the waves "
            "3657, 1595 and 3756 per centimetre, 0.03. Together 188.7, and measured 188.84 joules per kelvin and mole.")
def f(c):
    page(c, H)
    rows = [("flight", "mass 18.0106 u", f"{S[0]:.2f}"), ("turn", r"27.877, 14.512, 9.285 cm$^{-1}$; $s = 2$", f"{S[1]:.2f}"),
            ("shaking", r"3657, 1595, 3756 cm$^{-1}$", f"{S[2]:.2f}"), ("together", "", f"{sum(S):.1f}"), ("in the table", "", "188.84")]
    e, y1, _ = table(c, 0.3, 5.5, (2.9, 7.1, 2.8), ("part", "made from", "J/(mol K)"), rows, height=0.72, left=2,
                     colours={(0, -1): FLY, (1, -1): TURN, (2, -1): SHAKE, (4, -1): GREY})
    c.segment((e[0], y1 - 3 * 0.72), (e[-1], y1 - 3 * 0.72), width=0.7)
    words(c, 6.73, 0.35, "at 298.15 K and 1 bar", size=SMALL, color=GREY)
