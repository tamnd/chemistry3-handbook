"""I2, Chapter 10, fig:stb-error-three. The wrong drawing (ten ions with three each) and the right one (the shares as whole ions)."""
from _i2 import STRUT, cross, hook, page
from _i2_10 import AMMONIA, free_at_mean, ion, shares, whole

from chb.figlib import FULL, figure

H = 2.45


@figure("i2-10-error-all-take-three", size=(FULL, H), aspect="auto", kind="particles",
        alt="Left, with a cross: ten ions that all hold three dots. Right, with a hook: ten ions that hold one to five dots, four of them three. "
            "Both sides have thirty dots.")
def error(c):
    page(c, FULL, H)
    n = whole(shares(AMMONIA["Ni"], free_at_mean(AMMONIA["Ni"], 3)), 30)
    row = [k for k, m in enumerate(n) for _ in range(m)]
    assert sum(row) == 30 and len(row) == 10
    right = [row[i] for i in (4, 1, 8, 5, 0, 9, 3, 7, 2, 6)]
    for x0, words, order in ((0.15, "all have three", [3] * 10), (6.95, "three in the mean", right)):
        c.rounded_rect(x0, 0.95, x0 + 6.35, 5.1, 0.15, fill="#F8FAFC", color="#94A3B8", width=0.9)
        for i, k in enumerate(order):
            ion(c, x0 + 0.72 + 1.225 * (i % 5), 4.1 - 2.1 * (i // 5), k, r=0.52)
        c.text((x0 + 3.2, 5.65), STRUT + words, gap=0)
        c.text((x0 + 3.2, 0.45), STRUT + "30 ammonia on 10 ions", gap=0, color="mutedtext")
    cross(c, 1.35, 5.65)
    hook(c, 7.95, 5.65)
