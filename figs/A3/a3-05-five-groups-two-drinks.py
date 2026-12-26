"""A3, Chapter 5, fig:glw-groups. The results of five groups for two drinks, with the scatter of the readings."""

from _a3_05 import FULL, GLOW, ball, graph, page, words

from chb.figlib import figure


@figure("a3-05-five-groups-two-drinks", size=(FULL, 3.1), kind="graph",
        alt="Two graphs side by side, with the groups 1 to 5 on the flat axis and the quinine in the drink from 56 to 72 "
            "milligrams in a litre on the upright axis. In drink A the points lie at 61.8, 60.2, 64.7, 68.8 and 67.6. In "
            "drink B they lie at 60.5, 65.5, 63.2, 66.1 and 67.2. The bars at the points are short. A line in each graph "
            "marks the mean, near 64.5 in both.")
def fig(c):
    page(c, FULL, 3.1)
    rows = {"A": ((61.76, 1.21 / 92.59), (60.23, 0.15 / 87.43), (64.67, 0.66 / 93.91), (68.78, 1.02 / 95.19), (67.57, 0.78 / 94.80)),
            "B": ((60.48, 2.10 / 90.72), (65.52, 1.61 / 94.96), (63.19, 1.99 / 91.85), (66.09, 0.33 / 91.66), (67.21, 1.35 / 94.31))}
    for x0, (drink, points), mean in zip((1.2, 7.8), rows.items(), ("64.6", "64.5"), strict=True):
        f = graph(c, (x0, 1.35, x0 + 5.0, 6.4), (0.4, 5.6), (56, 72), (1, 2, 3, 4, 5), (56, 60, 64, 68, 72), "group", f"drink {drink}: quinine / (mg/L)")
        m = sum(v for v, _ in points) / 5
        assert f"{m:.1f}" == mean
        c.segment(f(0.6, m), f(5.4, m), color="ink", width=1.4)
        for i, (v, e) in enumerate(points, 1):
            for z in (v - v * e, v + v * e):
                p = f(i, z)
                c.segment((p[0] - 0.1, p[1]), (p[0] + 0.1, p[1]), color=GLOW, width=1.0)
            c.segment(f(i, v - v * e), f(i, v + v * e), color=GLOW, width=1.0)
            ball(c, *f(i, v), 0.1)
        words(c, x0 + 4.9, 1.75, f"mean {mean}", pos="left")
