"""O3, Chapter 10, fig:may-chloride. N of the chloride ion in five liquids, with the constant for the cation with E = -4.72."""

from _o3_10 import GREY, IN, PURPLE, at, page, partner, ruler, tint, words

from chb.figlib import FULL, figure

H = 2.7
FIVE = (("water", "water"), ("50 % ethanol", r"50\,\% ethanol"), ("methanol", "methanol"), ("80 % ethanol", r"80\,\% ethanol"), ("ethanol", "ethanol"))


def three(v):
    v = float(f"{v:.2g}")
    return f"{v:,.0f}" if v >= 10000 else f"{v:.0f}"


@figure("o3-10-same-chloride-five-solvents", size=(FULL, H), kind="graph",
        alt="Five bars for the number N of chloride: water 10.10, 50 percent ethanol 11.80, methanol 12.90, 80 percent ethanol 13.00, ethanol 14.70. Beside each the constant with "
            "the cation of E = -4.72, from 1700 to 970,000 L/(mol s).")
def chloride(c):
    page(c, FULL, H)
    place = ruler(c, 2.9, 9.4, 1.2, 9, 15, range(9, 16), r"$N$ of the chloride ion")
    for k, (name, t) in enumerate(FIVE):
        n, s = partner("chloride", name)
        y = 5.35 - 0.82 * k
        ink = IN if name == "water" else PURPLE
        words(c, 2.7, y, t, pos="left")
        c.segment((2.9, y), (place(n), y), color=tint(ink, 0.55), width=5)
        c.circle((place(n), y), 0.12, fill=ink, color=ink, width=0.5)
        words(c, place(n) + 0.25, y, f"${n:.2f}$", ink, "right")
        words(c, 12.6, y, three(10 ** at((n, s), -4.72)), pos="left")
    words(c, 12.9, 6.35, r"$k$ with $E = -4.72$", GREY, "left")
    words(c, 12.9, 5.95, "in L/(mol s)", GREY, "left")
