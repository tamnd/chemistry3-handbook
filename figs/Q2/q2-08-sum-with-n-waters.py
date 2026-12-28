"""Q2, Chapter 8, fig:sur-sum-with-n-waters. The computed Gibbs energy of hydration of a chloride ion against the number of water molecules by the piece,
from data/Q2/ion-and-waters. The sum is that of ex:sur-cycle."""
from _q2_08 import FULL, HYBRID, computed, figure, frame, lines, math, num, page, rows

KJ, RT = 2625.4996, 0.00831446262 * 298.15


def hydration():
    r = {x["particle"]: {k: float(v) for k, v in x.items() if k != "particle"} for x in rows("Q2", "ion-and-waters", "extract", "sums.csv")}
    w, i = r["water"], r["ion+0"]
    out = []
    for n in range(7):
        c = r["ion+%d" % n]
        e = c["B3LYP_wet_Eh"] - i["B3LYP_gas_Eh"] - n * w["B3LYP_wet_Eh"] + c["warm_1_bar_Eh"] - i["warm_1_bar_Eh"] - n * w["warm_1_bar_Eh"]
        out.append(KJ * e - n * RT * (math.log(24.7896) + math.log(55.34)))
    return out


@figure("q2-08-sum-with-n-waters", size=(FULL, 3.0), kind="graph", alt="TODO")
def chart(c):
    page(c, FULL, 3.0)
    g = hydration()
    print([round(v, 1) for v in g])
    low, high = 20 * int(min(*g, -375) // 20), 20 * (int(max(*g, -335) // 20) + 1)
    f = frame(c, (0, 6.4), (low, high), (1.7, 1.25, 12.9, 6.8))
    c.polygon([f(0, -373), f(6.4, -373), f(6.4, -340), f(0, -340)], color=None, fill="#E5E7EB")
    f.axes("", "", xticks=range(7), yticks=range(low, high + 1, 20), over=0)
    lines(c, 12.8, f(0, -340)[1] - 0.25, "between two published values", pos="left", color="muted", size="footnotesize")
    c.path(f.pts(range(7), g), color=HYBRID, width=1.4)
    for n, v in enumerate(g):
        computed(c, f(n, v), HYBRID, r=2.8)
        c.text(f(n, v), r"\strut " + num(v, 0), pos="right" if n == 0 else "above" if n == 6 or v >= max(g[n - 1], g[n + 1]) else "below", gap=6 if n == 0 else 5, color=HYBRID, size="footnotesize")
    lines(c, 7.3, 0.4, "water molecules by the piece")
    lines(c, 0.3, 7.3, "Gibbs energy of hydration of the ion, kJ/mol", pos="right", size="footnotesize", color="muted")
