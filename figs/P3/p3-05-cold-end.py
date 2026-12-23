"""P3, Chapter 5, fig:low-cold-end, the still picture of interactive/p3-cold-end. The heat capacity against the third power of the temperature."""

from _p3_05 import HEAT, SOLID, STOCK, YAXIS, dot, draw, grey, page, physics, top, words

from chb.figlib import FULL, figure

A = 0.1242 / 64                                                    # J/(mol K^4), from the value at 4 K


@figure("p3-05-cold-end", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="Heat capacity against the third power of the temperature, from 0 to 16 K. The points up to 10 K lie on a straight line through zero. At 14 K the line gives 5.33 and the table 4.93, and "
            "at 16 K the points are far below the line.")
def cold(c):
    page(c, FULL, 3.1)
    f = physics.Frame(c, (0, 4300), (0, 8.6), box=(1.1, 1.75, 13.0, 7.0))
    marks = (6, 8, 10, 12, 14, 16)
    f.axes("", "", "", "", xticks=[T ** 3 for T in marks], xticklabels=[""] * len(marks), yticks=(0, 2, 4, 6, 8))
    draw(c, f, [(0, 0), (16 ** 3, A * 16 ** 3)], STOCK, 1.2, "dashed")
    pts = [(T ** 3, cp) for T, cp, _ in SOLID if T <= 16]
    draw(c, f, pts, HEAT, 1.4)
    for (x, y), (T, _, _) in zip(pts, SOLID):
        dot(c, f(x, y), HEAT, 0.08, hollow=T < 13)
    assert abs(A * 512 - 0.994) < 0.001 and round(A * 14 ** 3, 2) == 5.33 and dict((r[0], r[1]) for r in SOLID)[14] == 4.932
    for T in marks:
        words(c, f(T ** 3, 0)[0], 1.4, f"{T} K", size="footnotesize")
        words(c, f(T ** 3, 0)[0], 0.95, f"{T ** 3}", "mutedtext", size="footnotesize")
    words(c, 7.1, 0.35, r"$T^3$ \strut in K$^3$", "mutedtext")
    words(c, *(f(14 ** 3, 5.33) + (-0.2, 0.15)), "line: 5.33", STOCK, pos="left")
    words(c, *(f(14 ** 3, 4.93) + (0.25, -0.2)), "table: 4.93", HEAT, pos="right")
    dot(c, f(500, 7.6), HEAT, 0.08)
    grey(c, *(f(500, 7.6) + (0.2, 0)), "measured", pos="right")
    dot(c, f(500, 6.7), HEAT, 0.08, hollow=True)
    grey(c, *(f(500, 6.7) + (0.2, 0)), "from the formula of Debye", pos="right")
    top(c, 7.5, YAXIS)
