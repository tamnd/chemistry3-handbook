"""Q2, Chapter 7, fig:cnf-lowest. The share of the lowest shape of four chains at 298.15 K, with 2.76 kJ/mol for each bend. Shapes with + and - side by side are left out. Counted here."""
from itertools import pairwise, product

from _q2_07 import EXACT, FULL, GREY, R, T0, XTB, exp, figure, page, rect, words


@figure("q2-07-error-lowest-is-all", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Four pairs of bars. The share of the lowest shape is 60 percent for butane, 40 for pentane, 26 for hexane and 17 for heptane. The share of all other shapes grows from 40 to 83 percent.")
def lowest(c):
    page(c, FULL, 2.7)
    out = []
    for n in range(1, 5):
        z = sum(exp(-2.76 * sum(x != 0 for x in w) / (R * T0)) for w in product((0, 1, -1), repeat=n) if all(a * b >= 0 for a, b in pairwise(w)))
        out.append(100 / z)
    assert [round(v, 1) for v in out] == [60.4, 39.5, 25.6, 16.6], out
    words(c, 0.2, 6.35, "share at 298 K, percent", pos="right", gap=0, color=GREY)
    for k, (name, v) in enumerate(zip(("butane", "pentane", "hexane", "heptane"), out)):
        y = 4.9 - 1.2 * k
        x0, w = 2.4, 10.6
        rect(c, x0, y, x0 + w * v / 100, y + 0.8, color=XTB, fill=XTB, k=0.55)
        rect(c, x0 + w * v / 100, y, x0 + w, y + 0.8, color=EXACT, fill=EXACT, k=0.85)
        words(c, 2.2, y + 0.4, name, pos="left", gap=0)
        words(c, x0 + w * v / 200, y + 0.4, f"{v:.0f}")
        words(c, x0 + w * (1 + v / 100) / 2, y + 0.4, f"{100 - v:.0f}")
    words(c, 2.4, 0.6, "the lowest shape", pos="right", gap=0, color=XTB)
    words(c, 13.0, 0.6, "all other shapes", pos="left", gap=0, color=EXACT)
