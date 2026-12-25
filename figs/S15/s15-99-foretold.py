"""S15, the milestone page, fig:s15-foretold. First the sheet with the number, then the cup on the scale."""

from _s15 import MARK, STRUT, WATER, open_cup, page, pocket_scale

from chb.figlib import FULL, figure, tint


@figure("s15-99-foretold", size=(FULL, 2.3), kind="drawing",
        alt="On the left, with the number 1, a sheet of paper with three lines to fill: my number, the date, and my name. A pencil lies beside it. An arrow leads to the right, to the number 2: a wide open cup "
            "with foam on a pocket scale. The display of the scale is empty but for the unit gram.")
def f(c):
    page(c, FULL, 2.3)
    y = 0.5
    c.segment((7.7, y), (13.2, y), color="muted", width=0.8)
    for x, n in ((0.45, "1"), (7.95, "2")):
        c.circle((x, 5.2), 0.3, color=MARK, width=1.0, fill=tint(MARK, 0.88))
        c.text((x, 5.2), STRUT + n, color=MARK)
    c.text((0.95, 5.2), STRUT + "say it", pos="right", gap=0)
    c.text((8.45, 5.2), STRUT + "then weigh", pos="right", gap=0)
    c.path([(0.6, 0.35), (5.3, 0.35), (5.3, 4.1), (4.75, 4.65), (0.6, 4.65)], closed=True, width=1.0, fill="white")
    c.path([(5.3, 4.1), (4.75, 4.1), (4.75, 4.65)], width=0.8)
    c.text((0.85, 4.15), STRUT + "This much gas will leave:", pos="right", gap=0)
    for v, name, unit in ((3.2, "my number", "g"), (2.2, "the date", ""), (1.2, "my name", "")):
        c.text((0.85, v), STRUT + name, pos="right", gap=0, color="mutedtext")
        c.segment((2.75, v - 0.16), (4.6, v - 0.16), width=0.7)
        if unit:
            c.text((4.72, v), STRUT + unit, pos="right", gap=0)
    # the pencil
    p, q = (5.6, 1.0), (6.35, 3.6)
    d = ((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2) ** 0.5
    u, n = ((q[0] - p[0]) / d, (q[1] - p[1]) / d), (-(q[1] - p[1]) / d * 0.13, (q[0] - p[0]) / d * 0.13)
    neck = (p[0] + 0.4 * u[0], p[1] + 0.4 * u[1])
    c.path([p, (neck[0] + n[0], neck[1] + n[1]), (neck[0] - n[0], neck[1] - n[1])], closed=True, width=0.7, fill=tint("#92400E", 0.75))
    c.path([(neck[0] + n[0], neck[1] + n[1]), (q[0] + n[0], q[1] + n[1]), (q[0] - n[0], q[1] - n[1]), (neck[0] - n[0], neck[1] - n[1])], closed=True, width=0.7,
           fill=tint("#B45309", 0.45))
    c.arrow((6.75, 2.5), (8.0, 2.5), color=MARK, width=1.6)
    top = pocket_scale(c, 10.45, y, r"\hspace{1.6em}g", 3.4)
    open_cup(c, 10.45, top, 3.6, 1.6, 0.4)
    for k in range(9):
        c.circle((9.25 + 0.3 * k, top + 0.68 + 0.05 * (k % 2)), 0.09 + 0.02 * (k % 3), n=16, width=0.5, color=WATER, fill="white")
    c.text((10.45, 3.45), STRUT + "soda and vinegar", color="mutedtext")
    c.text((10.45, 4.2), STRUT + "How much is it really?")
