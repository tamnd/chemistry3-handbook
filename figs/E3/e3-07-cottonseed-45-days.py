"""E3, Chapter 7, fig:oil-cottonseed. The peroxide value and the anisidine value of two cottonseed oils in 45 days."""

from _e3_07 import FAT, FULL, MEASURED, dot, figure, graph, page, table, words


@figure("e3-07-cottonseed-45-days", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Two graphs with filled points. Left, the peroxide values with error bars. The crude oil goes 59, 45, 45, 62, 50, 23, "
            "and the refined oil stays between 39 and 52. Right, the anisidine values. The refined oil stays near 5, and the crude "
            "oil rises from 0.1 to 1.6.")
def cottonseed(c):
    page(c, FULL, 2.9)
    rows = table("two-oils")
    days = [r["day"] for r in rows]
    f = graph(c, (0, 48), (0, 90), (1.1, 1.35, 6.3, 5.9), [0, 10, 20, 30, 40], [0, 20, 40, 60, 80], "time in days at 60 °C", "peroxide value in meq/kg")
    g = graph(c, (0, 48), (0, 7), (7.9, 1.35, 13.1, 5.9), [0, 10, 20, 30, 40], [0, 1, 2, 3, 4, 5, 6, 7], "time in days at 60 °C", "anisidine value")
    for name, color, shift in (("crude", MEASURED, -0.4), ("refined", FAT, 0.4)):
        for frame, key, dx in ((f, "peroxide", shift), (g, "anisidine", 0.0)):
            ys = [r[f"{key}_{name}"] for r in rows]
            frame.trace([d + dx for d in days], ys, color, 1.2)
            for r, y in zip(rows, ys, strict=True):
                x = r["day"] + dx
                if key == "peroxide":
                    s = r[f"{key}_{name}_sd"]
                    c.segment(frame.P((x, y - s)), frame.P((x, y + s)), color=color, width=1.0)
                dot(c, frame.P((x, y)), "full", color)
    words(c, *g.P((11, 5.45)), "refined", color=FAT)
    words(c, *g.P((25, 1.6)), "crude")
