"""I2, Chapter 10, fig:stb-ten-nickel. Ten nickel ions with thirty ammonia, as whole ions nearest to the shares. The moving figure is
interactive/ten-nickel-in-a-box, with ten to fifty ammonia."""
from _i2 import STRUT, page
from _i2_10 import AMMONIA, HUE, free_at_mean, ion, shares, whole

from chb.figlib import FULL, figure

H = 2.0


@figure("i2-10-ten-nickel-in-a-box", size=(FULL, H), aspect="auto", kind="particles", interactive="ten-nickel-in-a-box",
        alt="Ten nickel ions in two rows, each with six places round it. One ion has one ammonia, two have two, four have three, two have four and "
            "one has five. A line of numbers below says this again.")
def box(c):
    page(c, FULL, H)
    n = whole(shares(AMMONIA["Ni"], free_at_mean(AMMONIA["Ni"], 3)), 30)
    assert n == [0, 1, 2, 4, 2, 1, 0]
    c.rounded_rect(0.2, 0.2, 9.3, 4.9, 0.15, fill="#F8FAFC", color="#94A3B8", width=0.9)
    row = [k for k, m in enumerate(n) for _ in range(m)]
    order = [row[i] for i in (3, 0, 7, 4, 1, 8, 5, 9, 2, 6)]
    for i, k in enumerate(order):
        ion(c, 1.15 + 1.8 * (i % 5), 3.7 - 2.3 * (i // 5), k, r=0.72, hue=HUE[k])
    c.text((9.7, 4.6), STRUT + "ammonia: ions", pos="right", gap=0, color="mutedtext")
    for k in range(7):
        y = 4.0 - 0.58 * k
        c.label((10.0, y), rf"\mathbf{{{k}}}:", pos="right", gap=0, color=HUE[k])
        for j in range(n[k]):
            c.circle((10.85 + 0.42 * j, y), 0.15, fill=HUE[k], color=HUE[k], width=0.7)
        c.label((12.75, y), str(n[k]), pos="center", gap=0)
