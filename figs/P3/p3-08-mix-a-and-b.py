"""P3, Chapter 8, fig:fug-mix-table. The constants a and b of three gases and of their mixture at 723 K."""

from _p3_08 import COL, MATTER, TEX, WORK, blend, page, peng, rect, tint, words

from chb.figlib import FULL, figure

T = 723.15
X = {"NH3": 0.169, "N2": 0.831 / 4, "H2": 0.831 * 3 / 4}
WANT = {"NH3": ("0.169", "2.56", "0.0231"), "N2": ("0.208", "0.235", "0.0240"), "H2": ("0.623", "0.222", "0.0165"), "mix": ("1", "0.442", "0.0192")}


@figure("p3-08-mix-a-and-b", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="A table with bars. Ammonia: share 0.169, a 2.56, b 0.0231. Nitrogen: share 0.208, a 0.235, b 0.0240. Hydrogen: share 0.623, a 0.222, b 0.0165. Mixture: a 0.442, b 0.0192. The bar for "
            "a of ammonia is more than ten times as long as the other two; the bars for b are nearly alike.")
def table(c):
    page(c, FULL, 2.3)
    ab = {g: peng(g, T) for g in X}
    ab["mix"] = blend(X, T, 100)[2:]
    words(c, 1.0, 5.3, "gas", "mutedtext")
    words(c, 3.0, 5.3, "share $x$", "mutedtext")
    words(c, 4.4, 5.3, r"$a$ \strut in L² bar/mol²", "mutedtext", pos="right")
    words(c, 9.4, 5.3, r"$b$ \strut in L/mol", "mutedtext", pos="right")
    c.segment((0.2, 4.95), (13.3, 4.95), color="ink", width=0.9)
    c.segment((0.2, 1.4), (13.3, 1.4), color="ink", width=0.9)
    for y, g in zip((4.4, 3.2, 2.0, 0.8), ("NH3", "N2", "H2", "mix")):
        a, b = ab[g]
        x = X.get(g, 1)
        s = (f"{x:.3f}" if g != "mix" else "1", f"{a:.3g}", f"{b:.4f}")
        assert s == WANT[g], (g, s)
        words(c, 1.0, y, TEX.get(g, "mixture"), COL.get(g, "ink"))
        words(c, 3.0, y, s[0])
        words(c, 5.2, y, s[1], pos="left")
        rect(c, 5.4, y - 0.17, 5.4 + 3.4 * a / 2.56, y + 0.17, tint(WORK, 0.55), WORK)
        words(c, 10.5, y, s[2], pos="left")
        rect(c, 10.7, y - 0.17, 10.7 + 2.4 * b / 0.024, y + 0.17, tint(MATTER, 0.55), MATTER)
