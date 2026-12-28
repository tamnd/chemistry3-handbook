"""E3, Chapter 9, fig:nos-problem-thresholds. Two invented thresholds and two invented foods on a scale of powers of ten."""

from _e3_09 import FAT, FULL, GREY, WATER, dot, figure, graph, math, page, powers, words


@figure("e3-09-problem-thresholds", size=(FULL, 1.95), aspect="auto", kind="graph",
        alt="A scale of powers of ten in milligrams per litre with two rows. In water the threshold is 0.010, and a broth has 0.050. In oil the "
            "threshold is 0.80, and a salad oil has 0.20. All points are open rings.")
def thresholds(c):
    page(c, FULL, 1.95)
    ticks, names = powers(-3, 1)
    f = graph(c, (-3, 1), (0, 2), (2.2, 1.2, 13.0, 4.6), ticks, [], "concentration in mg/L (invented)", xl=names)
    for y, name, color, limit, food, has in ((1.45, "in water", WATER, 0.010, "broth", 0.050), (0.45, "in oil", FAT, 0.80, "salad oil", 0.20)):
        a, b = f.P((math.log10(limit), y)), f.P((math.log10(has), y))
        words(c, 2.0, a[1], name, "left", color)
        c.segment((a[0], a[1] - 0.45), (a[0], a[1] + 0.45), color=color, width=2.0)
        words(c, a[0] + (-0.15 if has > limit else 0.15), a[1] + 0.3, f"threshold {limit:.2g}" if limit < 0.1 else f"threshold {limit:.2f}", "left" if has > limit else "right", color)
        dot(c, b, "open", color, 0.12)
        words(c, b[0], b[1] + 0.42, f"{food}, {has:.2f}", color=GREY)
