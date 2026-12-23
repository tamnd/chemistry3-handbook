"""A2, Chapter 2, fig:mas-net-500. All formulas with a whole D in a window of 100 ppm to each side, near 166 u and near 500 u."""

from _a2_02 import FULL, GREY, STRUT, figure, formulas, page

ROWS = ((166, 166.0485, "near 166 u"), (500, 500.2200, "near 500 u"))


@figure("a2-02-problem-net-at-500", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Two axes with the distance from the middle in ppm, from minus 100 to plus 100. Above, near 166.0485, stand 8 lines far "
            "apart. Below, near 500.2200, stand 28 lines close together.")
def net_500(c):
    page(c, FULL, 2.7)
    x = lambda v: 7.7 + 0.052 * v
    for k, (number, mid, words) in enumerate(ROWS):
        y = 4.75 - 2.9 * k
        c.segment((x(-100), y), (x(100), y), color="ink", width=0.9)
        for f in formulas(number, whole=True):
            v = 1e6 * (f[0] - mid) / mid
            if abs(v) <= 100:
                c.segment((x(v), y), (x(v), y + 1.5), color="ink", width=1.3)
        c.text((0.2, y + 1.0), STRUT + words, pos="right", gap=0)
        c.text((0.2, y + 0.5), STRUT + f"middle {mid:.4f}", pos="right", gap=0, color="mutedtext")
        for v in range(-100, 101, 50):
            c.tick((x(v), y), (0, 1), length=5)
            c.text((x(v), y - 0.38), STRUT + (f"$+{v}$" if v > 0 else f"${v}$"), color="mutedtext")
    c.text((x(0), 0.6), STRUT + "distance from the middle in ppm")
