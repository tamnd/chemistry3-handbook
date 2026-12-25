"""I2, Chapter 10, fig:stb-three-views. What one sees, what is in it, what the symbols say. The ten ions are the shares at three in the
mean, rounded to whole ions. The colour is no measured one, and the water is left out."""
from _i2 import STRUT, page
from _i2_05 import glass
from _i2_10 import AMMONIA, free_at_mean, ion, shares, whole

from chb.figlib import FULL, figure

H = 2.35


@figure("i2-10-three-views-nickel-ammonia", size=(FULL, H), aspect="auto", kind="three-views",
        alt="Three panels. Left: a glass with one even colour. Middle: a circle with ten nickel ions that hold one to five dots. "
            "Right: the six steps in symbols, from nickel with one ammonia to nickel with six, each with its constant K1 to K6.")
def views(c):
    page(c, FULL, H)
    for x, t in ((1.75, "(a) what you see"), (6.15, "(b) what is in it"), (11.0, "(c) what the symbols say")):
        c.text((x, 5.6), STRUT + t, gap=0)
    glass(c, 1.75, 1.3, "#C7D7EE", w=2.1, h=3.2, full=0.76)
    c.text((1.75, 0.55), STRUT + "one colour", gap=0, color="mutedtext")
    n = whole(shares(AMMONIA["Ni"], free_at_mean(AMMONIA["Ni"], 3)), 30)
    assert n == [0, 1, 2, 4, 2, 1, 0]
    row = [k for k, m in enumerate(n) for _ in range(m)]
    order = [row[i] for i in (3, 0, 6, 8, 4, 1, 9, 2, 7, 5)]
    c.circle((6.15, 3.05), 2.12, fill="#F1F5F9", color="#94A3B8", width=0.9)
    spots = [(-0.62, 1.42), (0.62, 1.42), (-1.24, 0.42), (0, 0.42), (1.24, 0.42), (-1.24, -0.62), (0, -0.62), (1.24, -0.62), (-0.62, -1.56), (0.62, -1.56)]
    for (u, v), k in zip(spots, order, strict=True):
        ion(c, 6.15 + u, 3.05 + v, k, r=0.42)
    c.text((6.15, 0.55), STRUT + "ions side by side", gap=0, color="mutedtext")
    side = ["Ni^{2+}", "NiL^{2+}"] + [rf"NiL_{k}^{{2+}}" for k in range(2, 7)]
    for k in range(6):
        y = 4.85 - 0.72 * k
        c.label((9.95, y), rf"\mathrm{{{side[k]}}} + \mathrm{{L}} \rightleftharpoons \mathrm{{{side[k + 1]}}}", pos="center", gap=0)
        c.label((12.3, y), rf"K_{k + 1}", pos="right", gap=0, color="#1D4ED8")
    c.label((11.0, 0.55), r"\mathrm{L = NH_3}", pos="center", gap=0, color="mutedtext")
